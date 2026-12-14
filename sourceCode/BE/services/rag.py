# [pic: khoi] p2-2 rag chunking, embedding & local vector index (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import base64
import hashlib
import json
import logging
import math
import os
import re
import threading
import unicodedata
import zlib
from collections import Counter
from contextlib import contextmanager
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

from services.ai_logging import log_ai_failure
from services.llm_config import load_be_dotenv

load_be_dotenv()
try:
    import fcntl
except ImportError:
    fcntl = None  # type: ignore[assignment]

try:
    import msvcrt
except ImportError:
    msvcrt = None  # type: ignore[assignment]

RAG_DIR = Path(
    os.getenv(
        "RAG_DATA_DIR", str(Path(__file__).resolve().parent.parent / "data" / "rag")
    )
)
EMBED_DIM = 512
CHUNK_CHARS = 400
CHUNK_OVERLAP = 80
MIN_SCORE = 0.22  # raised from 0.12 to filter out-of-scope noise after weekday/abbreviation canonicalization
SECTION_MAX_CHARS = 900
SUBCHUNK_CHARS = 500
ACADEMIC_EMBED_MODEL = os.getenv(
    "ACADEMIC_EMBED_MODEL", "intfloat/multilingual-e5-small"
)
ACADEMIC_RERANKER_MODEL = (
    os.getenv(
        "ACADEMIC_RERANKER_MODEL", "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1"
    ).strip()
    or "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1"
)
ACADEMIC_DENSE_MIN_SCORE = 0.72
BM25_MIN_SCORE = 0.5
_logger = logging.getLogger(__name__)
_ACADEMIC_EMBEDDER = None
_ACADEMIC_EMBEDDER_FAILED = False
_EMBEDDER_LOCK = threading.Lock()
_ACADEMIC_RERANKER = None
_ACADEMIC_RERANKER_FAILED = False
_RERANKER_LOCK = threading.Lock()
_CACHE_LOCK = threading.Lock()
_INDEX_CACHE: dict[
    Path,
    tuple[int, int, tuple[str, str, str], list[dict], "BM25Index"],
] = {}


_EMBED_ABBREVIATIONS: dict[str, str] = {
    "xstk": "xac suat thong ke",
    "vtp": "vi tich phan",
    "vtp1": "vi tich phan 1",
    "vtp2": "vi tich phan 2",
    "dstt": "dai so tuyen tinh",
    "trr": "toan roi rac",
    "tth": "toan to hop",
    "ctdl": "cau truc du lieu va giai thuat",
    "ctdlgt": "cau truc du lieu va giai thuat",
    "ktlt": "ky thuat lap trinh",
    "nmlt": "nhap mon lap trinh",
    "lthdt": "lap trinh huong doi tuong",
    "oop": "lap trinh huong doi tuong",
    "hdh": "he dieu hanh",
    "mmt": "mang may tinh",
    "csdl": "co so du lieu",
    "cnpm": "cong nghe phan mem",
    "nmcnpm": "nhap mon cong nghe phan mem",
    "ttnt": "tri tue nhan tao",
    "tdtt": "tu duy tinh toan",
    "attt": "an toan thong tin",
    "khdl": "khoa hoc du lieu",
    "ktmt": "kien truc may tinh",
    "vl1": "vat ly dai cuong 1",
    "vl2": "vat ly dai cuong 2",
    "ktct": "kinh te chinh tri",
    "cnxh": "chu nghia xa hoi khoa hoc",
    "tthcm": "tu tuong ho chi minh",
    "lsd": "lich su dang",
    "pldc": "phap luat dai cuong",
    "gdtc": "giao duc the chat",
    "gdqp": "giao duc quoc phong va an ninh",
    "cntt": "cong nghe thong tin",
    "khmt": "khoa hoc may tinh",
    "httt": "he thong thong tin",
    "ktpm": "ky thuat phan mem",
    "tgmt": "thi giac may tinh",
    "khtn": "khoa hoc tu nhien",
    "clb": "cau lac bo",
    "gk": "giua ky",
    "ck": "cuoi ky",
}

_WEEKDAY_CANONICAL_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\b(?:thu\s*2|t2|monday|mon)\b"), " thu2mon "),
    (re.compile(r"\b(?:thu\s*3|t3|tuesday|tue)\b"), " thu3tue "),
    (re.compile(r"\b(?:thu\s*4|t4|wednesday|wed)\b"), " thu4wed "),
    (re.compile(r"\b(?:thu\s*5|t5|thursday)\b"), " thu5thu "),
    (re.compile(r"\b(?:thu\s*6|t6|friday|fri)\b"), " thu6fri "),
    (re.compile(r"\b(?:thu\s*7|t7|saturday|sat)\b"), " thu7sat "),
    (re.compile(r"\b(?:chu\s*nhat|sunday|sun)\b"), " chunhatsun "),
]


def fold(text: str) -> str:
    """lowercase + strip Vietnamese diacritics so 'đồ án' and 'do an' embed identically."""
    nfd = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    return "".join(c for c in nfd if unicodedata.category(c) != "Mn")


def _canonicalize_for_embed(text: str) -> str:
    """normalize weekdays into disjoint tokens and append expanded domain abbreviations."""
    folded = fold(text)
    for pattern, token in _WEEKDAY_CANONICAL_PATTERNS:
        folded = pattern.sub(token, folded)
    words = re.findall(r"\w+", folded)
    expansions = [_EMBED_ABBREVIATIONS[w] for w in words if w in _EMBED_ABBREVIATIONS]
    if expansions:
        return f"{folded} {' '.join(expansions)}"
    return folded


def embed(text: str, dim: int = EMBED_DIM) -> list[float]:
    """
    deterministic offline embedding (feature hashing of word unigrams/bigrams + char trigrams, L2-normalised).
    no network and no model download, so personal schedule text never leaves the host (P1-2). swap this one
    function for a sentence-transformer if a GPU budget is available; the index format stays the same.
    """
    words = re.findall(r"\w+", _canonicalize_for_embed(text))
    feats = list(words) + [f"{a}_{b}" for a, b in zip(words, words[1:])]
    for w in words:
        padded = f"^{w}$"
        feats += [padded[i : i + 3] for i in range(len(padded) - 2)]
    vec = [0.0] * dim
    for f in feats:
        h = zlib.crc32(f.encode("utf-8"))
        vec[h % dim] += 1.0 if (h >> 16) & 1 else -1.0
    norm = math.sqrt(sum(x * x for x in vec)) or 1.0
    return [x / norm for x in vec]


def _split_long_line(line: str, size: int) -> list[str]:
    """split a line exceeding `size` chars on sentence boundaries, then whitespace, keeping all text."""
    if len(line) <= size:
        return [line]
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", line) if s.strip()]
    units: list[str] = []
    cur = ""
    for sent in sentences:
        if len(sent) <= size:
            if cur and len(cur) + 1 + len(sent) > size:
                units.append(cur)
                cur = sent
            else:
                cur = f"{cur} {sent}".strip() if cur else sent
            continue
        if cur:
            units.append(cur)
            cur = ""
        rest = sent
        while len(rest) > size:
            cut = rest.rfind(" ", 0, size + 1)
            if cut <= 0:
                cut = size
            units.append(rest[:cut].strip())
            rest = rest[cut:].strip()
        if rest:
            cur = rest
    if cur:
        units.append(cur)
    return units or [line]


def chunk_text(
    text: str, size: int = CHUNK_CHARS, overlap: int = CHUNK_OVERLAP
) -> list[str]:
    """
    split extracted text into sentence- and line-safe chunks up to `size` chars without slicing mid-word
    or mid-sentence; overlap retains only complete trailing unit(s) that fit within `overlap`.
    """
    units: list[str] = []
    for raw_ln in text.splitlines():
        ln = raw_ln.strip()
        if ln:
            units.extend(_split_long_line(ln, size))

    chunks: list[str] = []
    current_units: list[str] = []
    current_len = 0
    for unit in units:
        added_len = len(unit) if not current_units else len(unit) + 1
        if current_units and current_len + added_len > size:
            chunks.append("\n".join(current_units))
            overlap_units: list[str] = []
            overlap_len = 0
            if overlap > 0:
                for prev_unit in reversed(current_units):
                    candidate_len = (
                        len(prev_unit)
                        if not overlap_units
                        else overlap_len + 1 + len(prev_unit)
                    )
                    if candidate_len > overlap or (
                        candidate_len + 1 + len(unit) > size
                    ):
                        break
                    overlap_units.insert(0, prev_unit)
                    overlap_len = candidate_len
            current_units = overlap_units
            current_len = overlap_len
        current_units.append(unit)
        current_len = current_len + len(unit) + (1 if len(current_units) > 1 else 0)
    if current_units:
        chunks.append("\n".join(current_units))
    return chunks


@dataclass
class StructuredChunk:
    text: str
    doc_title: str = ""
    current_section: str = ""
    section_path: list[str] = field(default_factory=list)


_MD_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")
_LEGAL_L1_RE = re.compile(r"^(?:Chương|CHƯƠNG|Phần|PHẦN)\s+\S+.*$")
_LEGAL_L2_RE = re.compile(r"^(?:Điều|ĐIỀU|Mục|MỤC|[IVXLCDM]+\.)\s+\S+.*$")
_DECORATIVE_RUN_RE = re.compile(r"\s*[—–\-_=─━]{4,}\s*")


def _is_caps_heading(line: str) -> bool:
    """true for short standalone uppercase section headings such as 'ƯU ĐIỂM CỦA CHƯƠNG TRÌNH'."""
    if not (3 <= len(line) <= 90) or line.endswith((".", "!", "?", ";", ":")):
        return False
    letters = [ch for ch in line if ch.isalpha()]
    return len(letters) >= 3 and all(ch.isupper() for ch in letters)


def _detect_heading(line: str) -> tuple[int, str] | None:
    md_m = _MD_HEADING_RE.match(line)
    if md_m:
        title = _DECORATIVE_RUN_RE.sub(" - ", md_m.group(2)).strip(" -")
        return (len(md_m.group(1)), title) if title else None
    if len(line) <= 120:
        if _LEGAL_L1_RE.match(line):
            return (1, line.strip())
        if _LEGAL_L2_RE.match(line):
            return (2, line.strip())
        if _is_caps_heading(line):
            return (2, line.strip())
    return None


def _build_contextual_header(doc_title: str, section_path: list[str]) -> str:
    parts: list[str] = []
    seen_folded: list[str] = []
    for raw in [doc_title, *section_path]:
        clean = raw.strip()
        if not clean:
            continue
        c_fold = fold(clean)
        if any(c_fold == prev or c_fold in prev for prev in seen_folded):
            continue
        parts.append(clean)
        seen_folded.append(c_fold)
    return " > ".join(parts)


def chunk_markdown_structured(
    raw_text: str,
    *,
    doc_title: str = "",
    section_max_chars: int = SECTION_MAX_CHARS,
    subchunk_chars: int = SUBCHUNK_CHARS,
    overlap: int = CHUNK_OVERLAP,
) -> list[StructuredChunk]:
    """split academic documents along section boundaries first, then attach contextual headers."""
    body = raw_text or ""
    resolved_title = doc_title.strip()
    fm_match = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", body, re.DOTALL)
    if fm_match:
        if not resolved_title:
            t_match = re.search(
                r'^title:\s*["\']?(.*?)["\']?\s*$', fm_match.group(1), re.MULTILINE
            )
            if t_match:
                resolved_title = t_match.group(1).strip()
        body = body[fm_match.end() :]

    sections: list[tuple[list[str], str]] = []
    path_stack: list[tuple[int, str]] = []
    buf: list[str] = []
    all_headings: list[str] = []

    def _flush() -> None:
        text_body = "\n".join(buf).strip()
        buf.clear()
        if text_body:
            sections.append(([t for _, t in path_stack], text_body))

    for raw_ln in body.splitlines():
        ln = raw_ln.strip()
        if not ln:
            continue
        heading = _detect_heading(ln)
        if heading is not None:
            _flush()
            lvl, title = heading
            all_headings.append(title)
            while path_stack and path_stack[-1][0] >= lvl:
                path_stack.pop()
            path_stack.append((lvl, title))
            continue
        cleaned = _DECORATIVE_RUN_RE.sub(" - ", ln)
        cleaned = re.sub(r"[ \t]{2,}", " ", cleaned).strip(" -")
        if cleaned:
            buf.append(cleaned)
    _flush()

    if not sections and all_headings:
        # heading-only list page (e.g. research groups or departments index): keep headings as body
        unique_headings = list(
            dict.fromkeys(h for h in all_headings if fold(h) != fold(resolved_title))
        )
        heading_body = "\n".join(unique_headings or all_headings)
        sections.append(([], heading_body))

    if not sections:
        return []

    out: list[StructuredChunk] = []
    for sec_path, sec_body in sections:
        header = _build_contextual_header(resolved_title, sec_path)
        prefix = f"[{header}]\n" if header else ""
        curr_sec = sec_path[-1] if sec_path else resolved_title
        if len(sec_body) <= section_max_chars:
            pieces = [sec_body]
        else:
            pieces = chunk_text(sec_body, size=subchunk_chars, overlap=overlap)
        for piece in pieces:
            out.append(
                StructuredChunk(
                    text=f"{prefix}{piece}",
                    doc_title=resolved_title,
                    current_section=curr_sec,
                    section_path=list(sec_path),
                )
            )
    return out


def _bm25_tokens(text: str) -> list[str]:
    return re.findall(r"\w+", _canonicalize_for_embed(text))


class BM25Index:
    """in-memory Okapi BM25 index built over canonicalised chunk tokens."""

    def __init__(self, texts: list[str], k1: float = 1.5, b: float = 0.75) -> None:
        self.k1 = k1
        self.b = b
        self.n_docs = len(texts)
        self.doc_lens: list[int] = []
        self.tfs: list[Counter[str]] = []
        df: Counter[str] = Counter()
        total_len = 0
        for txt in texts:
            toks = _bm25_tokens(txt)
            self.doc_lens.append(len(toks))
            total_len += len(toks)
            counts = Counter(toks)
            self.tfs.append(counts)
            for term in counts:
                df[term] += 1
        self.avgdl = (total_len / self.n_docs) if self.n_docs else 1.0
        self.idf: dict[str, float] = {
            term: math.log((self.n_docs - freq + 0.5) / (freq + 0.5) + 1.0)
            for term, freq in df.items()
        }

    def score_all(self, query: str) -> list[float]:
        if self.n_docs == 0:
            return []
        q_toks = list(dict.fromkeys(_bm25_tokens(query)))
        if not q_toks:
            return [0.0] * self.n_docs
        scores = [0.0] * self.n_docs
        for idx, counts in enumerate(self.tfs):
            dl = self.doc_lens[idx]
            norm_denom = self.k1 * (1.0 - self.b + self.b * (dl / self.avgdl))
            total = 0.0
            for term in q_toks:
                tf = counts.get(term, 0)
                if tf <= 0:
                    continue
                idf = self.idf.get(term, 0.0)
                total += idf * (tf * (self.k1 + 1.0)) / (tf + norm_denom)
            scores[idx] = total
        return scores


def _get_academic_embedder():
    """lazy-load multilingual-e5-small on CPU when installed and enabled; returns None otherwise."""
    global _ACADEMIC_EMBEDDER, _ACADEMIC_EMBEDDER_FAILED
    backend = os.getenv("ACADEMIC_EMBED_BACKEND", "").strip().lower()
    if backend == "hash":
        return None
    if os.getenv("PYTEST_CURRENT_TEST") and backend != "e5":
        return None
    if _ACADEMIC_EMBEDDER is not None:
        return _ACADEMIC_EMBEDDER
    if _ACADEMIC_EMBEDDER_FAILED:
        return None
    with _EMBEDDER_LOCK:
        if _ACADEMIC_EMBEDDER is not None:
            return _ACADEMIC_EMBEDDER
        if _ACADEMIC_EMBEDDER_FAILED:
            return None
        try:
            from sentence_transformers import SentenceTransformer  # type: ignore[import-not-found]

            _ACADEMIC_EMBEDDER = SentenceTransformer(ACADEMIC_EMBED_MODEL, device="cpu")
        except Exception:
            _ACADEMIC_EMBEDDER_FAILED = True
            return None
    return _ACADEMIC_EMBEDDER


def _get_academic_reranker():
    """lazy-load multilingual Cross-Encoder on CPU when installed and enabled; returns None otherwise."""
    global _ACADEMIC_RERANKER, _ACADEMIC_RERANKER_FAILED
    backend = os.getenv("ACADEMIC_RERANKER_BACKEND", "").strip().lower()
    if backend in {"off", "none", "disabled"}:
        return None
    if os.getenv("PYTEST_CURRENT_TEST") and backend != "cross-encoder":
        return None
    if _ACADEMIC_RERANKER is not None:
        return _ACADEMIC_RERANKER
    if _ACADEMIC_RERANKER_FAILED:
        return None
    with _RERANKER_LOCK:
        if _ACADEMIC_RERANKER is not None:
            return _ACADEMIC_RERANKER
        if _ACADEMIC_RERANKER_FAILED:
            return None
        try:
            from sentence_transformers import CrossEncoder  # type: ignore[import-not-found]

            _ACADEMIC_RERANKER = CrossEncoder(ACADEMIC_RERANKER_MODEL, device="cpu")
        except Exception:
            _ACADEMIC_RERANKER_FAILED = True
            return None
    return _ACADEMIC_RERANKER


def rerank_academic_pairs(query: str, texts: list[str]) -> list[float] | None:
    """score (query, chunk) pairs with multilingual Cross-Encoder and normalize logits to (0, 1)."""
    if not texts:
        return []
    reranker = _get_academic_reranker()
    if reranker is None:
        return None
    try:
        raw_scores = reranker.predict([(query, t) for t in texts])
        return [
            1.0 / (1.0 + math.exp(-max(-20.0, min(20.0, float(x))))) for x in raw_scores
        ]
    except Exception:
        return None


def embed_academic_batch(
    texts: list[str], *, is_query: bool = False
) -> tuple[list[list[float]], str]:
    """embed texts with multilingual-e5-small ('query:'/'passage:') or fall back to feature-hash-512."""
    if not texts:
        return [], "feature-hash-512"
    embedder = _get_academic_embedder()
    if embedder is not None:
        prefix = "query: " if is_query else "passage: "
        inputs = [f"{prefix}{t}" for t in texts]
        try:
            vecs = embedder.encode(inputs, normalize_embeddings=True)
            return ([list(map(float, row)) for row in vecs], ACADEMIC_EMBED_MODEL)
        except Exception:
            pass
    return ([embed(t) for t in texts], "feature-hash-512")


def embed_academic(text: str, *, is_query: bool = False) -> tuple[list[float], str]:
    """embed one academic text and return (vector, model_tag)."""
    vecs, model_tag = embed_academic_batch([text], is_query=is_query)
    return (vecs[0] if vecs else [0.0] * EMBED_DIM), model_tag


@dataclass
class Hit:
    text: str
    score: float
    source: str
    section: str = ""


@contextmanager
def _file_lock(lock_path: Path):
    """cross-process lockfile guard so concurrent VectorIndex writers serialize cleanly."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+b") as fh:
        if os.name == "nt" and msvcrt is not None:
            fh.seek(0)
            if fh.tell() == 0 and lock_path.stat().st_size == 0:
                fh.write(b"\x00")
                fh.flush()
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_LOCK, 1)
            try:
                yield
            finally:
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
        elif fcntl is not None:
            flock_fn = fcntl.flock
            lock_ex = fcntl.LOCK_EX
            lock_un = fcntl.LOCK_UN
            flock_fn(fh.fileno(), lock_ex)
            try:
                yield
            finally:
                flock_fn(fh.fileno(), lock_un)
        else:
            yield


_DEFAULT_ENCRYPTION_KEY = "dev-encryption-key-change-in-production"
_KDF_SALT = b"hcmus-university-life-assistant-v1-salt"
_KDF_ITERATIONS = 310_000
_warned_default_enc_key = False


class IndexDecryptionError(RuntimeError):
    pass


@lru_cache(maxsize=32)
def _derive_fernet_key(secret: str) -> bytes:
    derived = hashlib.pbkdf2_hmac(
        "sha256",
        secret.encode("utf-8"),
        _KDF_SALT,
        _KDF_ITERATIONS,
        dklen=32,
    )
    return base64.urlsafe_b64encode(derived)


def _fernet() -> Fernet:
    global _warned_default_enc_key

    secret = os.getenv("DATA_ENCRYPTION_KEY") or _DEFAULT_ENCRYPTION_KEY
    app_env = os.getenv("APP_ENV", "").strip().lower()
    in_dev_or_test = bool(os.getenv("PYTEST_CURRENT_TEST")) or app_env in {
        "development",
        "dev",
        "test",
        "",
    }
    is_strict_env = app_env in {"production", "prod", "staging"} or not in_dev_or_test

    if is_strict_env and (secret == _DEFAULT_ENCRYPTION_KEY or len(secret) < 32):
        raise RuntimeError(
            "DATA_ENCRYPTION_KEY must be set to a non-default secret (>= 32 chars) outside development/test"
        )

    if (
        secret == _DEFAULT_ENCRYPTION_KEY or len(secret) < 32
    ) and not _warned_default_enc_key:
        _warned_default_enc_key = True
        _logger.warning(
            "Using weak or default DATA_ENCRYPTION_KEY; set a >= 32-char secret before deployment."
        )

    return Fernet(_derive_fernet_key(secret))


def encrypt_text(plain: str) -> str:
    return _fernet().encrypt(plain.encode("utf-8")).decode("ascii")


def decrypt_text(token: str) -> str | None:
    try:
        return _fernet().decrypt(token.encode("ascii")).decode("utf-8")
    except (InvalidToken, ValueError, UnicodeEncodeError):
        if os.getenv("ALLOW_LEGACY_SHA256_DECRYPT", "0") == "1":
            secret = os.getenv("DATA_ENCRYPTION_KEY") or _DEFAULT_ENCRYPTION_KEY
            legacy_key = base64.urlsafe_b64encode(
                hashlib.sha256(secret.encode("utf-8")).digest()
            )
            try:
                return Fernet(legacy_key).decrypt(token.encode("ascii")).decode("utf-8")
            except (InvalidToken, ValueError, UnicodeEncodeError):
                return None
        return None


def _decode_index_payload(raw: bytes) -> tuple[list[dict], bool]:
    try:
        plaintext = raw.decode("utf-8")
        loaded = json.loads(plaintext)
        if isinstance(loaded, list):
            return loaded, False
    except (UnicodeDecodeError, json.JSONDecodeError):
        pass

    try:
        token = raw.decode("ascii")
        plaintext = decrypt_text(token)
        if plaintext is None:
            raise ValueError("Fernet decryption failed")

        loaded = json.loads(plaintext)
        if not isinstance(loaded, list):
            raise ValueError("Unexpected encrypted index structure")

        return loaded, True
    except (UnicodeDecodeError, ValueError, json.JSONDecodeError, RuntimeError) as exc:
        raise IndexDecryptionError(
            "Cannot read RAG index. Check DATA_ENCRYPTION_KEY or restore the original index."
        ) from exc


def _index_cache_key() -> tuple[str, str, str]:
    secret = os.getenv("DATA_ENCRYPTION_KEY") or _DEFAULT_ENCRYPTION_KEY
    app_env = os.getenv("APP_ENV", "").strip().lower()
    legacy = os.getenv("ALLOW_LEGACY_SHA256_DECRYPT", "0")

    return (
        hashlib.sha256(secret.encode("utf-8")).hexdigest(),
        app_env,
        legacy,
    )


class VectorIndex:
    """per-owner vector store persisted as a local utf-8 json file with mtime cache and BM25 index."""

    _lock = threading.Lock()

    def __init__(self, owner_id: int, directory: Path | None = None) -> None:
        self.owner_id = owner_id
        self.path = (directory or RAG_DIR) / f"owner_{int(owner_id)}.idx"
        self._lock_path = self.path.with_suffix(".idx.lock")
        self._items, self._bm25 = self._load_cached()

    def _load(self) -> list[dict]:
        if not self.path.is_file():
            return []

        try:
            raw = self.path.read_bytes()
            loaded, _ = _decode_index_payload(raw)
            return loaded
        except OSError as exc:
            raise IndexDecryptionError(f"Cannot read RAG index {self.path}") from exc

    def _load_cached(self) -> tuple[list[dict], BM25Index]:
        if not self.path.is_file():
            return [], BM25Index([])

        try:
            resolved = self.path.resolve()
            st = self.path.stat()
            sig = (st.st_mtime_ns, st.st_size)
            key_sig = _index_cache_key()
        except OSError:
            return [], BM25Index([])

        with _CACHE_LOCK:
            cached = _INDEX_CACHE.get(resolved)
            if (
                cached is not None
                and cached[0] == sig[0]
                and cached[1] == sig[1]
                and cached[2] == key_sig
            ):
                return cached[3], cached[4]

        loaded = self._load()
        bm25 = BM25Index([str(i.get("text", "")) for i in loaded])

        with _CACHE_LOCK:
            _INDEX_CACHE[resolved] = (
                sig[0],
                sig[1],
                key_sig,
                loaded,
                bm25,
            )

        return loaded, bm25

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)

        encrypted = False

        if self.path.is_file():
            try:
                _, encrypted = _decode_index_payload(self.path.read_bytes())
            except OSError as exc:
                raise IndexDecryptionError(
                    f"Cannot inspect existing RAG index {self.path}"
                ) from exc

        serialized = json.dumps(self._items, ensure_ascii=False)
        payload = encrypt_text(serialized) if encrypted else serialized

        tmp_path = self.path.with_name(
            f"{self.path.name}.{os.getpid()}.{threading.get_ident()}.tmp"
        )

        try:
            with tmp_path.open("w", encoding="ascii" if encrypted else "utf-8") as fh:
                fh.write(payload)
                fh.flush()
                os.fsync(fh.fileno())

            os.replace(tmp_path, self.path)

            self._bm25 = BM25Index([str(i.get("text", "")) for i in self._items])

            st = self.path.stat()

            with _CACHE_LOCK:
                _INDEX_CACHE[self.path.resolve()] = (
                    st.st_mtime_ns,
                    st.st_size,
                    _index_cache_key(),
                    self._items,
                    self._bm25,
                )
        except Exception:
            tmp_path.unlink(missing_ok=True)
            raise

    def __len__(self) -> int:
        return len(self._items)

    def uses_dense_model(self) -> bool:
        """true when stored chunks were embedded with a neural model such as multilingual-e5-small."""
        return any(
            "e5" in str(i.get("embed_model", "")).lower()
            or len(i.get("vec") or ()) != EMBED_DIM
            for i in self._items[:5]
        )

    def replace_source(self, source: str, chunks: list[str]) -> int:
        """re-import safe: drop all chunks previously indexed from `source`, then add the new ones."""
        return self.replace_sources_batch([(source, chunks)])

    def replace_sources_batch(self, source_chunks: list[tuple[str, list[str]]]) -> int:
        """batch replace chunks for multiple sources atomically after reloading disk state under lock."""
        target_sources = {src for src, _ in source_chunks}
        added = 0
        with self._lock, _file_lock(self._lock_path):
            self._items = self._load()
            self._items = [i for i in self._items if i["source"] not in target_sources]
            for src, chunks in source_chunks:
                for c in chunks:
                    self._items.append({"source": src, "text": c, "vec": embed(c)})
                    added += 1
            self._save()
        return added

    def replace_structured_sources_batch(
        self,
        source_chunks: list[tuple[str, list[StructuredChunk]]],
        *,
        use_academic_embedder: bool = True,
    ) -> int:
        """batch replace structure-aware chunks with section metadata and E5/hash embeddings."""
        target_sources = {src for src, _ in source_chunks}
        flat_items: list[tuple[str, StructuredChunk]] = [
            (src, chunk) for src, chunks in source_chunks for chunk in chunks
        ]
        texts = [chunk.text for _, chunk in flat_items]
        if use_academic_embedder:
            vecs, model_tag = embed_academic_batch(texts, is_query=False)
        else:
            vecs, model_tag = [embed(t) for t in texts], "feature-hash-512"

        with self._lock, _file_lock(self._lock_path):
            self._items = self._load()
            self._items = [i for i in self._items if i["source"] not in target_sources]
            for (src, chunk), vec in zip(flat_items, vecs):
                self._items.append(
                    {
                        "source": src,
                        "doc_title": chunk.doc_title,
                        "current_section": chunk.current_section,
                        "section_path": chunk.section_path,
                        "embed_model": model_tag,
                        "text": chunk.text,
                        "vec": vec,
                    }
                )
            self._save()
        return len(flat_items)

    def drop_sources_starting_with(self, prefix: str) -> int:
        """remove every chunk whose source name starts with `prefix`; returns how many were removed."""
        return self.drop_sources_matching(lambda s: s.startswith(prefix))

    def has_sources_matching(self, predicate) -> bool:
        """return True if any indexed chunk satisfies `predicate(source)`."""
        return any(predicate(i["source"]) for i in self._items)

    def drop_sources_matching(self, predicate) -> int:
        """remove every chunk whose source satisfies `predicate(source)` atomically under lock."""
        with self._lock, _file_lock(self._lock_path):
            self._items = self._load()
            kept = [i for i in self._items if not predicate(i["source"])]
            removed = len(self._items) - len(kept)
            if removed:
                self._items = kept
                self._save()
        return removed

    def clear(self) -> None:
        with self._lock, _file_lock(self._lock_path):
            self._items = []
            self._bm25 = BM25Index([])
            try:
                resolved = self.path.resolve()
                with _CACHE_LOCK:
                    _INDEX_CACHE.pop(resolved, None)
            except OSError:
                pass
            self.path.unlink(missing_ok=True)

    def search_bm25(self, query: str, k: int = 5) -> list[Hit]:
        if not self._items:
            return []
        scores = self._bm25.score_all(query)
        hits = [
            Hit(i["text"], sc, i["source"], section=str(i.get("current_section", "")))
            for i, sc in zip(self._items, scores)
            if sc > 0.0
        ]
        return sorted(hits, key=lambda h: h.score, reverse=True)[:k]

    def search_dense(self, query: str, k: int = 5) -> list[Hit]:
        if not self._items:
            return []
        if self.uses_dense_model() and _get_academic_embedder() is not None:
            q, _ = embed_academic(query, is_query=True)
        else:
            q = embed(query)
        q_len = len(q)
        scored = [
            Hit(
                i["text"],
                sum(a * b for a, b in zip(q, i["vec"])),
                i["source"],
                section=str(i.get("current_section", "")),
            )
            for i in self._items
            if len(i.get("vec") or ()) == q_len
        ]
        return sorted(scored, key=lambda h: h.score, reverse=True)[:k]

    def search(self, query: str, k: int = 3) -> list[Hit]:
        q = embed(query)
        q_len = len(q)
        scored = [
            Hit(
                i["text"],
                sum(a * b for a, b in zip(q, i["vec"])),
                i["source"],
                section=str(i.get("current_section", "")),
            )
            for i in self._items
            if len(i.get("vec") or ()) == q_len
        ]
        return sorted(scored, key=lambda h: h.score, reverse=True)[:k]


def ingest_file(
    owner_id: int, file_bytes: bytes, filename: str, directory: Path | None = None
) -> int:
    """
    input: owner_id, raw bytes of a .pdf/.png/.jpg/.csv/.md/.txt timetable, original filename.
    core logic: parser.extract_raw_text_from_file (pdf text layer / OCR for images) -> chunk -> embed -> index.
    output: number of chunks indexed. Extraction failure or empty text is logged as RAG_EXTRACTION_FAILED and
            raises ValueError so the API can tell the user instead of silently indexing nothing.
    """
    from services.parser import (
        extract_raw_text_from_file,  # lazy: pulls optional pdf/ocr deps
    )

    try:
        text = extract_raw_text_from_file(file_bytes, filename)
    except Exception as exc:  # parser raises on unsupported / OCR-less environments
        log_ai_failure(
            "RAG_EXTRACTION_FAILED",
            f"file:{filename}",
            f"{type(exc).__name__}: {exc}",
            user_id=owner_id,
        )
        raise ValueError(f"cannot extract text from {filename}: {exc}") from exc
    chunks = chunk_text(text)
    if not chunks:
        log_ai_failure(
            "RAG_EXTRACTION_FAILED",
            f"file:{filename}",
            "extracted text was empty",
            user_id=owner_id,
        )
        raise ValueError(f"no readable text found in {filename}")
    return VectorIndex(owner_id, directory).replace_source(filename, chunks)


TIMETABLE_SOURCE_PREFIX = "timetable-"
_WEEKDAY_VN = {
    "MON": "Thứ 2",
    "TUE": "Thứ 3",
    "WED": "Thứ 4",
    "THU": "Thứ 5",
    "FRI": "Thứ 6",
    "SAT": "Thứ 7",
    "SUN": "Chủ nhật",
}


def describe_timetable_row(row) -> str:
    """one human-readable line for a committed timetable row (a duck-typed ParsedCsvRow / CsvRowPayload)."""
    day = _WEEKDAY_VN.get(
        getattr(getattr(row, "weekday", None), "value", getattr(row, "weekday", None))
        or "",
        "",
    )
    kind = getattr(row.kind, "value", row.kind)
    where = f", phòng {row.room}" if getattr(row, "room", None) else ""
    code = f"{row.course_code} " if getattr(row, "course_code", "") else ""
    when = f"{day} " if day else ""
    return (
        f"{code}{row.title} ({kind}): {when}{row.start_time:%H:%M}-{row.end_time:%H:%M}{where}, "
        f"từ {row.first_date.isoformat()} đến {row.last_date.isoformat()}"
    )


def index_timetable_rows(
    owner_id: int,
    batch_id: str,
    rows: list,
    replace_previous: bool = False,
    directory: Path | None = None,
) -> int:
    """
    P1-4: index structured timetable data (the rows a student just confirmed) as searchable text so the AI can
    retrieve "what classes do I have on Monday" context instead of relying on static parsing.
    Each import batch is its own source, so importing a second file does not erase the first; a replacing
    import first drops every earlier timetable source (same rule as the database re-import).
    """
    index = VectorIndex(owner_id, directory)
    if replace_previous:
        index.drop_sources_starting_with(TIMETABLE_SOURCE_PREFIX)
    chunks = chunk_text(chr(10).join(describe_timetable_row(r) for r in rows))
    return (
        index.replace_source(f"{TIMETABLE_SOURCE_PREFIX}{batch_id}", chunks)
        if chunks
        else 0
    )


def is_academic_e5_active(owner_id: int, directory: Path | None = None) -> bool:
    """true when the academic index stores dense E5 vectors and the local E5 embedder is active."""
    if _get_academic_embedder() is None:
        return False
    return VectorIndex(owner_id, directory).uses_dense_model()


def retrieve_bm25(
    owner_id: int,
    query: str,
    k: int = 5,
    directory: Path | None = None,
) -> list[Hit]:
    """top-k BM25 chunks exceeding BM25_MIN_SCORE."""
    index = VectorIndex(owner_id, directory)
    if len(index) == 0:
        return []
    return [h for h in index.search_bm25(query, k) if h.score >= BM25_MIN_SCORE]


def retrieve_dense(
    owner_id: int,
    query: str,
    k: int = 5,
    directory: Path | None = None,
    log_misses: bool = True,
) -> list[Hit]:
    """top-k dense chunks using E5 (threshold 0.72) when available, else feature-hash-512 (0.22)."""
    index = VectorIndex(owner_id, directory)
    if len(index) == 0:
        return []
    use_e5 = index.uses_dense_model() and _get_academic_embedder() is not None
    threshold = ACADEMIC_DENSE_MIN_SCORE if use_e5 else MIN_SCORE
    hits = [h for h in index.search_dense(query, k) if h.score >= threshold]
    if not hits and log_misses:
        best = index.search_dense(query, 1)
        log_ai_failure(
            "RAG_LOW_SCORE" if best else "RAG_EMPTY_RETRIEVAL",
            query,
            f"best score {best[0].score:.3f} < {threshold}" if best else "empty index",
            user_id=owner_id,
            retrieved_context=[b.text for b in best],
        )
    return hits


def retrieve(
    owner_id: int,
    query: str,
    k: int = 3,
    directory: Path | None = None,
    log_misses: bool = True,
) -> list[Hit]:
    """top-k chunks for `query`; logs RAG_EMPTY_RETRIEVAL / RAG_LOW_SCORE so prompts can be tuned later."""
    index = VectorIndex(owner_id, directory)
    if len(index) == 0:
        return []  # user has not indexed anything; not a failure
    hits = [h for h in index.search(query, k) if h.score >= MIN_SCORE]
    if not hits and log_misses:
        best = index.search(query, 1)
        log_ai_failure(
            "RAG_LOW_SCORE" if best else "RAG_EMPTY_RETRIEVAL",
            query,
            f"best score {best[0].score:.3f} < {MIN_SCORE}" if best else "empty index",
            user_id=owner_id,
            retrieved_context=[b.text for b in best],
        )
    return hits
