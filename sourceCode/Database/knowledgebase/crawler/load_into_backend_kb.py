"""
Feed the collected knowledge-base pages into the backend's shared academic search index, so
POST /api/v1/search/academic/ask can answer from them (retrieval-augmented generation).

Each Markdown page is indexed under its public `source_url` (extracted from YAML frontmatter) so
end-user citations always link to verifiable official web pages; running it again replaces that
source's chunks instead of duplicating them. The index is encrypted with the backend's
DATA_ENCRYPTION_KEY, so run this with the SAME environment (RAG_DATA_DIR, DATA_ENCRYPTION_KEY)
as the server.

    python sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py --dry-run
    python sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py --site fit
    python sourceCode/Database/knowledgebase/crawler/load_into_backend_kb.py --rebuild
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

KB_DIR = Path(__file__).resolve().parent.parent
BE_DIR = KB_DIR.parent.parent / "BE"
DATA_DIR = KB_DIR.parents[2] / "database" / "UniInfo"

_SITE_HOME_URLS: dict[str, str] = {
    "hcmus": "https://hcmus.edu.vn/",
    "fit": "https://www.fit.hcmus.edu.vn/",
    "math": "https://www.math.hcmus.edu.vn/",
    "phys": "https://phys.hcmus.edu.vn/",
    "chem": "https://www.chemistry.hcmus.edu.vn/",
    "bio": "https://fbb.hcmus.edu.vn/",
    "geo": "https://geology.hcmus.edu.vn/",
    "env": "https://environment.hcmus.edu.vn/",
    "fetel": "https://fetel.hcmus.edu.vn/",
    "mst": "https://mst.hcmus.edu.vn/",
}


def _parse_uniinfo_markdown(raw_text: str, site_id: str) -> tuple[str, str]:
    """extract public source_url from yaml frontmatter and clean raw markdown decorations from body."""
    default_url = _SITE_HOME_URLS.get(site_id, "https://hcmus.edu.vn/")
    source_url = default_url
    body = raw_text
    fm_match = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", raw_text, re.DOTALL)
    if fm_match:
        fm_block = fm_match.group(1)
        url_match = re.search(r'^source_url:\s*["\']?(https?://[^\s"\']+)["\']?', fm_block, re.MULTILINE)
        if url_match:
            source_url = url_match.group(1).strip()
        body = raw_text[fm_match.end():]

    cleaned_lines: list[str] = []
    for raw_ln in body.splitlines():
        ln = raw_ln.strip()
        if not ln:
            continue
        ln = re.sub(r"^#{1,6}\s+", "", ln)
        ln = re.sub(r"\s*[—–\-_=─━]{4,}\s*", " - ", ln)
        ln = re.sub(r"[ \t]{2,}", " ", ln).strip(" -")
        if ln:
            cleaned_lines.append(ln)
    return source_url, "\n".join(cleaned_lines)


def _extract_uniinfo_document(raw_text: str, site_id: str) -> tuple[str, str, str]:
    """extract public source_url, doc_title, and body preserving markdown section headings."""
    default_url = _SITE_HOME_URLS.get(site_id, "https://hcmus.edu.vn/")
    source_url = default_url
    doc_title = ""
    body = raw_text
    fm_match = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", raw_text, re.DOTALL)
    if fm_match:
        fm_block = fm_match.group(1)
        url_match = re.search(r'^source_url:\s*["\']?(https?://[^\s"\']+)["\']?', fm_block, re.MULTILINE)
        if url_match:
            source_url = url_match.group(1).strip()
        title_match = re.search(r'^title:\s*["\']?(.*?)["\']?\s*$', fm_block, re.MULTILINE)
        if title_match:
            doc_title = title_match.group(1).strip()
        body = raw_text[fm_match.end() :]
    return source_url, doc_title, body


def _is_legacy_md_source(source: str) -> bool:
    """return True for old internal '<site>__<file>.md' source labels that should be purged."""
    return not source.startswith(("http://", "https://")) and source.endswith(".md")


def load(
    data_dir: Path = DATA_DIR,
    site: str | None = None,
    dry_run: bool = False,
    rag_dir: Path | None = None,
    rebuild: bool = False,
) -> dict:
    """returns {"pages": n, "chunks": n, "failed": [(file, reason)]}"""
    if str(BE_DIR) not in sys.path:
        sys.path.insert(0, str(BE_DIR))
    from services.rag import VectorIndex, chunk_markdown_structured  # imported late: needs the backend packages
    from services.search_engine import ACADEMIC_KB_OWNER_ID, _get_academic_kb_dir

    result = {"pages": 0, "chunks": 0, "failed": []}
    by_source: dict[str, list] = {}
    for md in sorted(data_dir.glob("*/*.md")):
        if site and md.parent.name != site:
            continue
        if dry_run:
            result["pages"] += 1
            continue
        raw_text = md.read_text(encoding="utf-8-sig", errors="ignore").strip()
        source_url, doc_title, body = _extract_uniinfo_document(raw_text, md.parent.name)
        chunks = chunk_markdown_structured(body, doc_title=doc_title) if body.strip() else []
        if not chunks:
            result["failed"].append((f"{md.parent.name}/{md.name}", "no text extracted from document"))
            continue
        by_source.setdefault(source_url, []).extend(chunks)
        result["pages"] += 1
    if by_source and not dry_run:
        kb_dir = _get_academic_kb_dir(rag_dir)
        idx = VectorIndex(ACADEMIC_KB_OWNER_ID, directory=kb_dir)
        if rebuild:
            idx.clear()
        else:
            idx.drop_sources_matching(_is_legacy_md_source)
        result["chunks"] = idx.replace_structured_sources_batch(list(by_source.items()), use_academic_embedder=True)
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site")
    ap.add_argument("--dry-run", action="store_true", help="only count the pages that would be indexed")
    ap.add_argument("--rebuild", action="store_true", help="clear existing academic index before rebuilding")
    ap.add_argument("--data-dir", type=Path, default=DATA_DIR)
    args = ap.parse_args()
    out = load(args.data_dir, args.site, args.dry_run, rebuild=args.rebuild)
    print(("would index" if args.dry_run else "indexed"), f"{out['pages']} pages, {out['chunks']} chunks; failed: {out['failed']}")
    return 1 if out["failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
