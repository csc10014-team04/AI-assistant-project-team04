# [pic: khoi] p2-2 rag chunking, embedding & encrypted vector index (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import json
import logging
import math
import os
import re
import threading
import unicodedata
import zlib
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

from services.ai_logging import log_ai_failure
from services.privacy import decrypt_text, encrypt_text

try:
    import fcntl
except ImportError:
    fcntl = None  # type: ignore[assignment]

try:
    import msvcrt
except ImportError:
    msvcrt = None  # type: ignore[assignment]

RAG_DIR = Path(os.getenv("RAG_DATA_DIR", str(Path(__file__).resolve().parent.parent / "data" / "rag")))
EMBED_DIM = 512
CHUNK_CHARS = 400
CHUNK_OVERLAP = 80
MIN_SCORE = 0.22  # raised from 0.12 to filter out-of-scope noise after weekday/abbreviation canonicalization
_logger = logging.getLogger(__name__)


class IndexDecryptionError(RuntimeError):
    """raised when writing to an existing vector index whose ciphertext cannot be decrypted."""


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


def chunk_text(text: str, size: int = CHUNK_CHARS, overlap: int = CHUNK_OVERLAP) -> list[str]:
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
                    candidate_len = len(prev_unit) if not overlap_units else overlap_len + 1 + len(prev_unit)
                    if candidate_len > overlap or (candidate_len + 1 + len(unit) > size):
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
class Hit:
    text: str
    score: float
    source: str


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
            flock_fn = getattr(fcntl, "flock")
            lock_ex = getattr(fcntl, "LOCK_EX")
            lock_un = getattr(fcntl, "LOCK_UN")
            flock_fn(fh.fileno(), lock_ex)
            try:
                yield
            finally:
                flock_fn(fh.fileno(), lock_un)
        else:
            yield


class VectorIndex:
    """per-owner vector store persisted as one Fernet-encrypted JSON file (local encryption, P1-2)."""

    _lock = threading.Lock()

    def __init__(self, owner_id: int, directory: Path | None = None) -> None:
        self.owner_id = owner_id
        self.path = (directory or RAG_DIR) / f"owner_{int(owner_id)}.idx"
        self._lock_path = self.path.with_suffix(".idx.lock")
        self._decryption_failed: bool = False
        self._items: list[dict] = self._load()

    def _load(self) -> list[dict]:
        self._decryption_failed = False
        if not self.path.is_file():
            return []
        plain = decrypt_text(self.path.read_text(encoding="ascii"))
        if plain is None:
            self._decryption_failed = True
            _logger.error(
                "Failed to decrypt RAG index %s; refusing silent overwrite until key is restored or clear() is called.",
                self.path,
            )
            return []
        try:
            loaded = json.loads(plain)
        except json.JSONDecodeError:
            self._decryption_failed = True
            _logger.error("Corrupted JSON payload in encrypted RAG index %s; refusing silent overwrite.", self.path)
            return []
        if not isinstance(loaded, list):
            self._decryption_failed = True
            _logger.error("Unexpected payload structure in RAG index %s; refusing silent overwrite.", self.path)
            return []
        return loaded

    def _save(self) -> None:
        if self._decryption_failed:
            raise IndexDecryptionError(
                f"Refusing to overwrite unreadable encrypted index {self.path}; restore DATA_ENCRYPTION_KEY or call clear() explicitly."
            )
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = encrypt_text(json.dumps(self._items))
        tmp_path = self.path.with_name(f"{self.path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
        try:
            with tmp_path.open("w", encoding="ascii") as fh:
                fh.write(payload)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp_path, self.path)
        except Exception:
            tmp_path.unlink(missing_ok=True)
            raise

    def __len__(self) -> int:
        return len(self._items)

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
            self._decryption_failed = False
            self._items = []
            self.path.unlink(missing_ok=True)

    def search(self, query: str, k: int = 3) -> list[Hit]:
        q = embed(query)
        scored = [Hit(i["text"], sum(a * b for a, b in zip(q, i["vec"])), i["source"]) for i in self._items]
        return sorted(scored, key=lambda h: h.score, reverse=True)[:k]


def ingest_file(owner_id: int, file_bytes: bytes, filename: str, directory: Path | None = None) -> int:
    """
    input: owner_id, raw bytes of a .pdf/.png/.jpg/.csv/.md/.txt timetable, original filename.
    core logic: parser.extract_raw_text_from_file (pdf text layer / OCR for images) -> chunk -> embed -> index.
    output: number of chunks indexed. Extraction failure or empty text is logged as RAG_EXTRACTION_FAILED and
            raises ValueError so the API can tell the user instead of silently indexing nothing.
    """
    from services.parser import extract_raw_text_from_file  # lazy: pulls optional pdf/ocr deps

    try:
        text = extract_raw_text_from_file(file_bytes, filename)
    except Exception as exc:  # parser raises on unsupported / OCR-less environments
        log_ai_failure("RAG_EXTRACTION_FAILED", f"file:{filename}", f"{type(exc).__name__}: {exc}", user_id=owner_id)
        raise ValueError(f"cannot extract text from {filename}: {exc}") from exc
    chunks = chunk_text(text)
    if not chunks:
        log_ai_failure("RAG_EXTRACTION_FAILED", f"file:{filename}", "extracted text was empty", user_id=owner_id)
        raise ValueError(f"no readable text found in {filename}")
    return VectorIndex(owner_id, directory).replace_source(filename, chunks)


TIMETABLE_SOURCE_PREFIX = "timetable-"
_WEEKDAY_VN = {"MON": "Thứ 2", "TUE": "Thứ 3", "WED": "Thứ 4", "THU": "Thứ 5", "FRI": "Thứ 6", "SAT": "Thứ 7", "SUN": "Chủ nhật"}


def describe_timetable_row(row) -> str:
    """one human-readable line for a committed timetable row (a duck-typed ParsedCsvRow / CsvRowPayload)."""
    day = _WEEKDAY_VN.get(getattr(getattr(row, "weekday", None), "value", getattr(row, "weekday", None)) or "", "")
    kind = getattr(row.kind, "value", row.kind)
    where = f", phòng {row.room}" if getattr(row, "room", None) else ""
    code = f"{row.course_code} " if getattr(row, "course_code", "") else ""
    when = f"{day} " if day else ""
    return (f"{code}{row.title} ({kind}): {when}{row.start_time:%H:%M}-{row.end_time:%H:%M}{where}, "
            f"từ {row.first_date.isoformat()} đến {row.last_date.isoformat()}")


def index_timetable_rows(owner_id: int, batch_id: str, rows: list, replace_previous: bool = False,
                         directory: Path | None = None) -> int:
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
    return index.replace_source(f"{TIMETABLE_SOURCE_PREFIX}{batch_id}", chunks) if chunks else 0


def retrieve(owner_id: int, query: str, k: int = 3, directory: Path | None = None,
             log_misses: bool = True) -> list[Hit]:
    """top-k chunks for `query`; logs RAG_EMPTY_RETRIEVAL / RAG_LOW_SCORE so prompts can be tuned later."""
    index = VectorIndex(owner_id, directory)
    if len(index) == 0:
        return []  # user has not indexed anything; not a failure
    hits = [h for h in index.search(query, k) if h.score >= MIN_SCORE]
    if not hits and log_misses:
        best = index.search(query, 1)
        log_ai_failure("RAG_LOW_SCORE" if best else "RAG_EMPTY_RETRIEVAL", query,
                       f"best score {best[0].score:.3f} < {MIN_SCORE}" if best else "empty index", user_id=owner_id,
                       retrieved_context=[b.text for b in best])
    return hits
