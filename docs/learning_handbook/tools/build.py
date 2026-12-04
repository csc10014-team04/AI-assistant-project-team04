"""Build the reference pages and the coverage tables of the learning handbook.

    python docs/learning_handbook/tools/build.py

Hand-written notes live in ../_source/*.txt; everything marked "tự động dò" comes from `ast` over the tracked files.
Reads the repository, writes only inside docs/learning_handbook/.

Note format:  "=== <repo path>" + free Markdown, then per definition "--- <qualname>" with fields
M: purpose, F: flow, K: knowledge, E: common errors, IO: extra input/output note, T: extra test note.
"""
from __future__ import annotations

import ast
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

from inventory import ROOT, Def, definitions, tracked_files

BOOK = ROOT / "docs" / "learning_handbook"
SOURCE = BOOK / "_source"
OUT = BOOK / "reference"
HTTP_METHODS = {"get", "post", "put", "patch", "delete"}

# page file -> (title, path predicates); first match wins, order matters
PAGES: list[tuple[str, str, tuple[str, ...]]] = [
    ("01-be-nen-tang.md", "Backend: hợp đồng dùng chung và điểm khởi động",
     ("sourceCode/BE/models.py", "sourceCode/BE/database.py", "sourceCode/BE/main.py")),
    ("02-be-routers.md", "Backend: routers (HTTP API)", ("sourceCode/BE/routers/",)),
    ("03-be-bao-mat-van-hanh.md", "Backend services: bảo mật, cấu hình, vận hành",
     tuple(f"sourceCode/BE/services/{n}.py" for n in ("__init__", "security", "privacy", "llm_config", "ai_logging", "inference_queue", "telemetry"))),
    ("04-be-ai-nlu-rag.md", "Backend services: NLU, RAG, tìm kiếm, knowledge base",
     tuple(f"sourceCode/BE/services/{n}.py" for n in ("nlu", "normalizer", "temporal", "rag", "search_engine", "kb_models")) + ("sourceCode/BE/tools/",)),
    ("05-be-lich-va-nhap-lieu.md", "Backend services: xếp lịch, kiểm xung đột, parser",
     tuple(f"sourceCode/BE/services/{n}.py" for n in ("proposals", "validator", "parser", "study_program", "academic_profile"))
     + ("sourceCode/BE/data/",)),
    ("06-fe-nen-tang.md", "Frontend: khởi động, API client, lưu trữ, nhắc lịch",
     tuple(f"sourceCode/FE/{n}.py" for n in ("main", "screen_manager", "api_client", "secure_store", "oauth_flow", "alarm_queue", "event_store", "fallback", "mock_data", "notifier"))
     + ("sourceCode/FE/service/",)),
    ("07-fe-man-hinh.md", "Frontend: các màn hình",
     tuple(f"sourceCode/FE/{n}.py" for n in ("auth_screen", "calendar_screen", "search_screen", "chat_screen", "chat_history_sidebar"))),
    ("08-fe-modal-sidebar.md", "Frontend: hộp thoại và sidebar", ("sourceCode/FE/event_modals.py", "sourceCode/FE/side_bar_menu.py")),
    ("09-database-va-knowledge-base.md", "Database, triển khai Docker, knowledge base, AI host",
     ("sourceCode/Database/", "sourceCode/AI-host/")),
    ("10-build-ci-qa.md", "Build, CI, cấu hình repo, script QA",
     ("sourceCode/BE/Dockerfile", "sourceCode/BE/.dockerignore", "sourceCode/BE/requirements-backend.txt", "requirements-", "sourceCode/FE/buildozer.spec",
      "sourceCode/FE/android_res/", ".github/", ".gitignore", ".gitattributes", "scripts/", "QA  docs/")),
    ("11-tests.md", "Kiểm thử", ("tests/", "sourceCode/BE/tests/")),
    ("12-tai-lieu-va-du-lieu.md", "Tài liệu và dữ liệu đi kèm repo", ("",)),
]


def page_of(path: str) -> str:
    for name, _, prefixes in PAGES:
        if any(path.startswith(p) for p in prefixes):
            return name
    raise AssertionError(path)


def is_test_file(path: str) -> bool:
    return path.endswith(".py") and (path.startswith("tests/") or path.startswith("sourceCode/BE/tests/"))


# --------------------------------------------------------------------------- notes
def load_notes() -> tuple[dict[str, str], dict[tuple[str, str], dict[str, str]], list[str]]:
    files: dict[str, str] = {}
    defs: dict[tuple[str, str], dict[str, str]] = {}
    problems: list[str] = []
    for src in sorted(SOURCE.glob("*.txt")):
        path = qual = field = None
        body: list[str] = []

        def close_file() -> None:
            if path is not None and qual is None:
                if path in files:
                    problems.append(f"{src.name}: duplicate file note {path}")
                files[path] = "\n".join(body).strip()

        for line in src.read_text(encoding="utf-8").splitlines():
            if line.startswith("=== "):
                close_file()
                path, qual, field, body = line[4:].strip(), None, None, []
            elif line.startswith("--- ") and path is not None and len(line) > 4:
                close_file()
                qual, field = line[4:].strip(), None
                if (path, qual) in defs:
                    problems.append(f"{src.name}: duplicate note {path}::{qual}")
                defs[(path, qual)] = {}
            elif qual is None:
                body.append(line)
            else:
                m = re.match(r"^(IO|M|F|K|E|T): ?(.*)$", line)
                if m:
                    field = m.group(1)
                    defs[(path, qual)][field] = m.group(2)
                elif field and line.strip():
                    defs[(path, qual)][field] += " " + line.strip()
        close_file()
    return files, defs, problems


# --------------------------------------------------------------------------- facts from the code
def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8-sig")


def unparse(node: ast.AST | None, limit: int = 90) -> str:
    if node is None:
        return ""
    text = " ".join(ast.unparse(node).split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def signature(d: Def) -> str:
    n = d.node
    if isinstance(n, ast.ClassDef):
        bases = ", ".join(unparse(b, 60) for b in n.bases)
        return f"class {n.name}({bases})" if bases else f"class {n.name}"
    text = " ".join(ast.unparse(n.args).split())
    ret = f" -> {unparse(n.returns, 80)}" if n.returns else ""
    return f"{d.kind} {n.name}({text}){ret}"


def inputs_outputs(d: Def) -> str:
    n = d.node
    if isinstance(n, ast.ClassDef):
        fields = []
        for item in n.body:
            if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
                fields.append(f"`{item.target.id}: {unparse(item.annotation, 50)}`")
            elif isinstance(item, ast.Assign):
                fields += [f"`{t.id}`" for t in item.targets if isinstance(t, ast.Name)]
        methods = [i.name for i in n.body if isinstance(i, (ast.FunctionDef, ast.AsyncFunctionDef))]
        parts = []
        if fields:
            parts.append("Trường: " + ", ".join(fields) + ".")
        if methods:
            parts.append("Method: " + ", ".join(f"`{m}`" for m in methods) + ".")
        return " ".join(parts) or "Lớp không khai báo trường ở thân lớp."
    a = n.args
    params = a.posonlyargs + a.args + a.kwonlyargs + ([a.vararg] if a.vararg else []) + ([a.kwarg] if a.kwarg else [])
    names = [f"`{p.arg}`" + (f" (`{unparse(p.annotation, 50)}`)" if p.annotation else "") for p in params if p.arg not in ("self", "cls", "proxy_self")]
    inp = "Vào: " + (", ".join(names) if names else "không có tham số") + "."
    if n.returns:
        out = f"Ra: `{unparse(n.returns, 80)}`."
    else:
        returns = [r for r in own_nodes(n) if isinstance(r, ast.Return) and r.value is not None]
        yields = any(isinstance(r, (ast.Yield, ast.YieldFrom)) for r in own_nodes(n))
        out = "Ra: generator." if yields else ("Ra: có trả giá trị (không khai báo kiểu)." if returns else "Ra: không trả giá trị (tác dụng phụ).")
    return f"{inp} {out}"


def own_nodes(func: ast.AST):
    """nodes of a function body without nested definitions."""
    stack = list(ast.iter_child_nodes(func))
    while stack:
        node = stack.pop()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        yield node
        stack.extend(ast.iter_child_nodes(node))


def called_names(node: ast.AST) -> list[str]:
    found: list[tuple[int, int, str]] = []
    for c in ast.walk(node):
        if isinstance(c, ast.Call):
            f = c.func
            name = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else None)
            if name:
                found.append((c.lineno, c.col_offset, name))
    ordered: list[str] = []
    for _, _, name in sorted(found):
        if name not in ordered:
            ordered.append(name)
    return ordered


def raised(node: ast.AST) -> list[str]:
    out: list[str] = []
    for r in own_nodes(node):
        if isinstance(r, ast.Raise) and r.exc is not None:
            text = unparse(r.exc, 70)
            if text not in out:
                out.append(text)
    return out


def routes(path: str) -> dict[str, tuple[str, str]]:
    """function name -> (METHOD, full url) for FastAPI route decorators."""
    tree = ast.parse(read(path))
    prefixes: dict[str, str] = {}
    for n in tree.body:
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call) and getattr(n.value.func, "id", "") == "APIRouter":
            prefix = next((k.value.value for k in n.value.keywords if k.arg == "prefix" and isinstance(k.value, ast.Constant)), "")
            for t in n.targets:
                if isinstance(t, ast.Name):
                    prefixes[t.id] = prefix
    out = {}
    for n in ast.walk(tree):
        if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for dec in n.decorator_list:
            if (isinstance(dec, ast.Call) and isinstance(dec.func, ast.Attribute) and dec.func.attr in HTTP_METHODS
                    and isinstance(dec.func.value, ast.Name) and dec.args and isinstance(dec.args[0], ast.Constant)):
                out[n.name] = (dec.func.attr.upper(), prefixes.get(dec.func.value.id, "") + dec.args[0].value)
    return out


def string_of(node: ast.AST) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        return "".join(v.value if isinstance(v, ast.Constant) else "{x}" for v in node.values)
    return None


class TestIndex:
    """what every test function refers to: identifiers and (METHOD, url) calls."""

    def __init__(self, py_files: list[str]):
        self.cases: list[tuple[str, str, set[str], list[tuple[str, str]], str]] = []
        for path in py_files:
            if not is_test_file(path):
                continue
            source = read(path)
            for d in definitions(path):
                if not isinstance(d.node, (ast.FunctionDef, ast.AsyncFunctionDef)) or not d.node.name.startswith("test_"):
                    continue
                names: set[str] = set()
                urls: list[tuple[str, str]] = []
                for n in ast.walk(d.node):
                    if isinstance(n, ast.Name):
                        names.add(n.id)
                    elif isinstance(n, ast.Attribute):
                        names.add(n.attr)
                    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in HTTP_METHODS and n.args:
                        url = string_of(n.args[0])
                        if url and url.startswith("/"):
                            urls.append((n.func.attr.upper(), url.split("?")[0]))
                self.cases.append((path, d.qualname, names, urls, source))

    def related(self, d: Def, route: tuple[str, str] | None) -> list[str]:
        simple = d.node.name
        module = Path(d.path).stem
        owner = d.qualname.rsplit(".", 1)[0] if "." in d.qualname else None
        pattern = re.compile("^" + re.sub(r"\\\{[^}]*\\\}", "[^/]+", re.escape(route[1])) + "$") if route else None
        hits = []
        for path, case, names, urls, source in self.cases:
            by_name = (not simple.startswith("__") and simple in names and re.search(rf"\b{module}\b", source) is not None
                       and (owner is None or owner.split(".")[0] in source))
            by_route = bool(pattern) and any(m == route[0] and pattern.match(u) for m, u in urls)
            if by_name or by_route:
                hits.append(f"`{path}::{case}`")
        return hits


def module_links(py_files: list[str]) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    """repo-internal imports: path -> imported paths, and the reverse."""
    table: dict[str, str] = {}
    for p in py_files:
        parts = Path(p).with_suffix("").parts
        if p.startswith("sourceCode/BE/"):
            table[".".join(parts[2:])] = p
        elif p.startswith("sourceCode/FE/"):
            table[".".join(parts[2:])] = p
        elif "crawler" in p:
            table[parts[-1]] = p
    uses: dict[str, list[str]] = defaultdict(list)
    used_by: dict[str, list[str]] = defaultdict(list)
    for p in py_files:
        for n in ast.walk(ast.parse(read(p))):
            mods: list[str] = []
            if isinstance(n, ast.Import):
                mods = [a.name for a in n.names]
            elif isinstance(n, ast.ImportFrom) and n.module and n.level == 0:
                mods = [n.module] + [f"{n.module}.{a.name}" for a in n.names]
            for m in mods:
                target = table.get(m)
                if not target or target == p:
                    continue
                if p.startswith("sourceCode/FE/") != target.startswith("sourceCode/FE/"):
                    continue
                if target not in uses[p]:
                    uses[p].append(target)
                    used_by[target].append(p)
    return uses, used_by


# --------------------------------------------------------------------------- rendering
SAFE_IPS = {"127.0.0.1", "0.0.0.0", "10.0.2.2", "100.64.0.0"}  # loopback, wildcard, Android emulator, a documented range


def redact(text: str) -> str:
    """the repository is public: values copied from test code must not put addresses into the handbook."""
    text = re.sub(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])", lambda m: m.group(0) if m.group(0) in SAFE_IPS else "<IP>", text)
    return re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}", "<email>", text)


def anchor(path: str, qual: str | None = None) -> str:
    raw = path if qual is None else f"{path}--{qual}"
    return re.sub(r"[^A-Za-z0-9_]+", "-", raw.encode("ascii", "backslashreplace").decode()).strip("-").lower()


def repo_link(path: str, line: int | None = None) -> str:
    url = "../../../" + quote(path)
    return f"[{path}{':' + str(line) if line else ''}]({url}{'#L' + str(line) if line else ''})"


def listing(paths: list[str], limit: int = 14) -> str:
    shown = ", ".join(f"`{p}`" for p in paths[:limit])
    return shown + (f" và {len(paths) - limit} file khác" if len(paths) > limit else "")


def humanize(name: str) -> str:
    return re.sub(r"^test_", "", name).replace("_", " ").strip()


def test_entry(d: Def, note: dict[str, str] | None) -> str:
    n = d.node
    doc = ast.get_docstring(n)
    out = [f'<a id="{anchor(d.path, d.qualname)}"></a>', f"<!-- def: {d.path}::{d.qualname} -->", f"#### `{d.qualname}`", ""]
    if note:
        purpose = note.get("M", "")
    elif doc:
        purpose = "(docstring) " + " ".join(doc.split())[:300]
    elif isinstance(n, ast.ClassDef):
        purpose = f"(tự động dò) Lớp hỗ trợ kiểm thử `{n.name}`."
    elif n.name.startswith("test_"):
        purpose = f"(suy từ tên) Kiểm chứng: {humanize(n.name)}."
    else:
        purpose = f"(suy từ tên) Hàm hỗ trợ kiểm thử: {humanize(n.name)}."
    out.append(f"- **Mục đích.** {purpose}")
    out.append(f"- **Input/Output (tự động dò).** {inputs_outputs(d)}")
    if note and note.get("F"):
        out.append(f"- **Luồng.** {note['F']}")
    if not isinstance(n, ast.ClassDef):
        calls = [c for c in called_names(n) if c not in {"len", "str", "int", "isinstance", "list", "range", "set", "dict"}]
        asserts = [unparse(a.test, 100) for a in sorted((x for x in ast.walk(n) if isinstance(x, ast.Assert)), key=lambda x: x.lineno)]
        if calls:
            out.append("- **Lời gọi theo thứ tự (tự động dò).** " + ", ".join(f"`{c}`" for c in calls[:10]) + (" …" if len(calls) > 10 else ""))
        if asserts:
            shown = "; ".join(f"`{a}`" for a in asserts[:3])
            out.append(f"- **Khẳng định (tự động dò, {len(asserts)}).** {shown}")
    if note:
        out.append(f"- **Kiến thức.** {note.get('K', '')}")
        out.append(f"- **Lỗi thường gặp.** {note.get('E', '')}")
    out.append(f"- **Vị trí.** {repo_link(d.path, n.lineno)}")
    return "\n".join(out) + "\n"


def code_entry(d: Def, note: dict[str, str], tests: list[str], route: tuple[str, str] | None, repo_names: set[str]) -> str:
    n = d.node
    trivial_k = "Không có gì riêng ngoài kiến thức nền của file (xem đầu mục)."
    trivial_e = "Không ghi nhận lỗi riêng; xem lỗi chung ở đầu mục file."
    k = note.get("K", "").strip()
    e = note.get("E", "").strip()
    out = [f'<a id="{anchor(d.path, d.qualname)}"></a>', f"<!-- def: {d.path}::{d.qualname} -->", f"### `{d.qualname}`", "",
           f"`{signature(d)}`" if "`" not in signature(d) else f"``{signature(d)}``", "",
           f"- **Mục đích.** {note.get('M', '')}"]
    if route:
        out.append(f"- **Route (tự động dò).** `{route[0]} {route[1]}`")
    io = inputs_outputs(d)
    if note.get("IO"):
        io += " " + note["IO"]
    out.append(f"- **Input/Output (tự động dò).** {io}")
    out.append(f"- **Luồng xử lý.** {note.get('F', '')}")
    out.append(f"- **Kiến thức cần học.** {trivial_k if k.startswith('Không đáng kể') else k}")
    out.append(f"- **Lỗi thường gặp.** {trivial_e if e.startswith('Không đáng kể') else e}")
    if not isinstance(n, ast.ClassDef):
        inner = [c for c in called_names(n) if c in repo_names and c != n.name]
        if inner:
            out.append("- **Gọi tới trong repo (tự động dò theo tên).** " + ", ".join(f"`{c}`" for c in inner[:14]))
        errs = raised(n)
        if errs:
            out.append("- **Ném lỗi (tự động dò).** " + "; ".join(f"`{x}`" for x in errs[:6]))
    if tests:
        out.append(f"- **Test liên quan (tự động dò, {len(tests)}).** " + ", ".join(tests[:6]) + (" …" if len(tests) > 6 else ""))
    else:
        out.append("- **Test liên quan (tự động dò).** Không thấy test gọi trực tiếp theo tên hoặc route; có thể chỉ được phủ gián tiếp hoặc chưa có test.")
    if note.get("T"):
        out.append(f"- **Ghi chú test.** {note['T']}")
    out.append(f"- **Vị trí.** {repo_link(d.path, n.lineno)}")
    return "\n".join(out) + "\n"


def uniinfo_meta(path: str) -> tuple[str, str]:
    text = read(path)
    url = re.search(r"^source_url:\s*(\S+)", text, re.M)
    title = re.search(r'^title:\s*"?(.*?)"?\s*$', text, re.M)
    if title:
        raw = title.group(1)
    else:
        raw = next((ln.lstrip("# ").strip() for ln in text.splitlines() if ln.startswith("#")), Path(path).stem)
    return raw.replace("|", "\\|")[:110], url.group(1) if url else ""


def main() -> int:
    files = tracked_files()
    py_files = [f for f in files if f.endswith(".py")]
    file_notes, def_notes, problems = load_notes()
    all_defs = {p: definitions(p) for p in py_files}
    known = {(p, d.qualname) for p, ds in all_defs.items() for d in ds}
    for key in def_notes:
        if key not in known:
            problems.append(f"note without definition: {key[0]}::{key[1]}")
    for path in file_notes:
        if path not in files:
            problems.append(f"note for untracked file: {path}")
    for key in sorted(known):
        if not is_test_file(key[0]):
            note = def_notes.get(key)
            if not note or not all(note.get(f, "").strip() for f in "MFKE"):
                problems.append(f"missing or incomplete note: {key[0]}::{key[1]}")
    uni = [f for f in files if f.startswith("database/UniInfo/") and f.endswith(".md") and not f.endswith("README.md")]
    for f in files:
        if f not in file_notes and f not in uni:
            problems.append(f"missing file note: {f}")
    if problems:
        print("\n".join(problems[:80]))
        print(f"{len(problems)} problem(s); nothing written")
        return 1

    uses, used_by = module_links(py_files)
    tests = TestIndex(py_files)
    repo_names = {d.node.name for ds in all_defs.values() for d in ds if not d.node.name.startswith("__")}
    repo_names -= {"get", "post", "put", "run", "start", "stop", "open", "load", "search", "add", "update", "read", "check", "create", "close", "text"}
    OUT.mkdir(exist_ok=True)
    by_page: dict[str, list[str]] = defaultdict(list)
    for f in files:
        by_page[page_of(f)].append(f)

    for name, title, _ in PAGES:
        paths = by_page.get(name, [])
        paths.sort(key=lambda p: (p.startswith("database/UniInfo/"), not p.endswith(".py"), p))
        chunks = [f"# {title}", "", "[Về mục lục](../README.md) · [Bảng đối chiếu](../90-doi-chieu.md)", "",
                  "> Phần ghi **(tự động dò)** do script sinh từ mã bằng `ast`; phần còn lại viết tay sau khi đọc mã. "
                  "Sinh lại: `python docs/learning_handbook/tools/build.py`.", "", "## Mục lục trang", ""]
        for p in paths:
            if p in uni:
                continue
            count = len(all_defs.get(p, []))
            chunks.append(f"- [`{p}`](#{anchor(p)})" + (f" ({count} định nghĩa)" if count else ""))
        if any(p in uni for p in paths):
            chunks.append("- [Trang đã crawl trong `database/UniInfo`](#uniinfo)")
        chunks.append("")
        for p in paths:
            if p in uni:
                continue
            chunks += [f'<a id="{anchor(p)}"></a>', f"<!-- file: {p} -->", f"## `{p}`", "", file_notes[p], ""]
            if p.endswith(".py"):
                facts = [f"- **File:** {repo_link(p)}"]
                if uses.get(p):
                    facts.append(f"- **Import nội bộ (tự động dò):** {listing(uses[p])}")
                if used_by.get(p):
                    facts.append(f"- **Được import bởi (tự động dò):** {listing(used_by[p])}")
                chunks += facts + [""]
            else:
                chunks += [f"- **File:** {repo_link(p)}", ""]
            defs = all_defs.get(p, [])
            if is_test_file(p):
                if defs:
                    chunks += ["### Định nghĩa trong file", "",
                               "Mục của hàm test được dựng tự động từ docstring, tên, lời gọi và `assert`; kiến thức và lỗi chung xem phần đầu file và [lộ trình](../01-lo-trinh-hoc.md).", ""]
                    chunks += [test_entry(d, def_notes.get((p, d.qualname))) for d in defs]
            else:
                rt = routes(p) if p.endswith(".py") and p.startswith(("sourceCode/BE/", "sourceCode/Database/")) else {}
                for d in defs:
                    route = rt.get(d.node.name)
                    chunks.append(code_entry(d, def_notes[(p, d.qualname)], tests.related(d, route), route, repo_names))
        pages_md = [p for p in paths if p in uni]
        if pages_md:
            chunks += ['<a id="uniinfo"></a>', "## Trang đã crawl trong `database/UniInfo`", "",
                       "Mỗi file là một trang web công khai do `kb_crawler.py` lưu (front matter: `source_url`, `title`, `fetched_at`, `sha256`). "
                       "Vai trò chung: đầu vào của `kb_extract.py` và `load_into_backend_kb.py`. Không sửa tay; crawl lại để cập nhật. "
                       "Bảng dưới được dò tự động từ front matter.", "", "| File | Tiêu đề | Nguồn |", "|---|---|---|"]
            for p in pages_md:
                t, u = uniinfo_meta(p)
                chunks.append(f"| <!-- file: {p} -->[{p.removeprefix('database/UniInfo/')}](../../../{quote(p)}) | {t} | {u} |")
            chunks.append("")
        (OUT / name).write_text(redact("\n".join(chunks)).rstrip() + "\n", encoding="utf-8", newline="\n")

    # coverage tables
    total = sum(len(v) for v in all_defs.values())
    n_tests = sum(len(v) for p, v in all_defs.items() if is_test_file(p))
    lines = ["# Bảng đối chiếu file và định nghĩa", "", "[Về mục lục](README.md)", "",
             "Sinh bởi `tools/build.py`, script dừng nếu thiếu ghi chú cho file hoặc định nghĩa.", "",
             f"- File được git theo dõi (không tính chính handbook): **{len(files)}**",
             f"- Định nghĩa `class`/`def` dò bằng `ast`: **{total}** (mã sản phẩm và công cụ: {total - n_tests}, trong file test: {n_tests})",
             f"- Mục viết tay đủ 4 trường cho mã sản phẩm và công cụ: **{total - n_tests}/{total - n_tests}**",
             f"- Mục trong file test viết tay: **{sum(1 for k in def_notes if is_test_file(k[0]))}**; còn lại dựng tự động từ mã", "",
             "## 1. File", "", "| File | Tài liệu | Số định nghĩa |", "|---|---|---|"]
    for f in files:
        page = page_of(f)
        target = f"reference/{page}#{'uniinfo' if f in uni else anchor(f)}"
        lines.append(f"| `{f}` | [{page}]({target}) | {len(all_defs.get(f, []))} |")
    lines += ["", "## 2. Định nghĩa", ""]
    for p in py_files:
        if not all_defs[p]:
            continue
        lines += [f"### `{p}`", "", "| Dòng | Loại | Tên | Mục |", "|---|---|---|---|"]
        for d in all_defs[p]:
            lines.append(f"| {d.node.lineno} | {d.kind} | `{d.qualname}` | [xem](reference/{page_of(p)}#{anchor(p, d.qualname)}) |")
        lines.append("")
    (BOOK / "90-doi-chieu.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"built {len(by_page)} reference pages: {len(files)} files, {total} definitions ({total - n_tests} product/tooling, {n_tests} in tests)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
