"""Independent coverage check of the generated handbook.

    python docs/learning_handbook/tools/verify.py

Deliberately shares no code with build.py / inventory.py: it lists files with git and definitions with its own
`ast.NodeVisitor`, then reads only the generated Markdown. Exit code 1 when anything is missing.
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
BOOK = ROOT / "docs" / "learning_handbook"
FIELDS = ("**Mục đích.**", "**Input/Output", "**Luồng xử lý.**", "**Kiến thức cần học.**", "**Lỗi thường gặp.**", "**Test liên quan")


class Names(ast.NodeVisitor):
    def __init__(self) -> None:
        self.stack: list[str] = []
        self.found: Counter[str] = Counter()

    def _definition(self, node) -> None:
        self.found[".".join(self.stack + [node.name])] += 1
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()

    visit_FunctionDef = visit_AsyncFunctionDef = visit_ClassDef = _definition


def main() -> int:
    listed = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8").split("\0")
    files = [f for f in listed if f and not f.startswith("docs/learning_handbook/")]
    pages = {p: p.read_text(encoding="utf-8") for p in sorted((BOOK / "reference").glob("*.md"))}
    text = "\n".join(pages.values())
    problems: list[str] = []

    marked_files = Counter(re.findall(r"<!-- file: (.+?) -->", text))
    problems += [f"file not described: {f}" for f in files if marked_files[f] != 1]

    sections: dict[str, str] = {}
    for body in pages.values():
        parts = re.split(r"<!-- def: (.+?) -->", body)
        for key, section in zip(parts[1::2], parts[2::2]):
            sections[key] = section.split("<a id=")[0]

    expected: Counter[str] = Counter()
    for f in files:
        if f.endswith(".py"):
            visitor = Names()
            visitor.visit(ast.parse((ROOT / f).read_text(encoding="utf-8-sig")))
            for name, count in visitor.found.items():
                expected[f"{f}::{name}"] = count

    documented: Counter[str] = Counter(re.sub(r"#\d+(?=\.|$)", "", key) for key in sections)
    for key, count in expected.items():
        if documented[key] != count:
            problems.append(f"definition {key}: {count} in code, {documented[key]} documented")
    problems += [f"documented but not in code: {k}" for k in documented if k not in expected]

    for key, section in sections.items():
        path = key.split("::")[0]
        if path.startswith(("tests/", "sourceCode/BE/tests/")):
            if "**Mục đích.**" not in section or "**Input/Output" not in section:
                problems.append(f"test entry incomplete: {key}")
            continue
        for field in FIELDS:
            if field not in section:
                problems.append(f"{key}: missing {field}")
        if re.search(r"\*\*(Mục đích|Luồng xử lý|Kiến thức cần học|Lỗi thường gặp)\.\*\*[ \t]*\n", section):
            problems.append(f"{key}: empty field")

    anchors = {p: set(re.findall(r'<a id="([^"]+)"></a>', body)) for p, body in pages.items()}
    links = 0
    for md in [*BOOK.glob("*.md"), *pages]:
        for target in re.findall(r"\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path, _, fragment = target.partition("#")
            dest = (md.parent / unquote(path)).resolve() if path else md.resolve()
            links += 1
            if not dest.exists():
                problems.append(f"{md.name}: broken link {target}")
            elif fragment and dest in {p.resolve() for p in pages} and not fragment.startswith("L"):
                if fragment not in anchors[next(p for p in pages if p.resolve() == dest)]:
                    problems.append(f"{md.name}: missing anchor {target}")

    for line in problems[:60]:
        print("PROBLEM:", line)
    tests = sum(c for k, c in expected.items() if k.startswith(("tests/", "sourceCode/BE/tests/")))
    print(f"files {len(files)} | definitions {sum(expected.values())} (in tests {tests}) | links checked {links} | problems {len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
