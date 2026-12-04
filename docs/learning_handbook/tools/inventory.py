"""Shared inventory helpers: tracked files and every function/class definition (via ast)."""
from __future__ import annotations

import ast
import subprocess
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HANDBOOK = "docs/learning_handbook/"


def tracked_files() -> list[str]:
    """Files known to git, excluding this handbook itself."""
    out = subprocess.check_output(["git", "-c", "core.quotepath=off", "ls-files"], cwd=ROOT, encoding="utf-8")
    return [f for f in out.splitlines() if not f.startswith(HANDBOOK)]


@dataclass
class Def:
    path: str
    qualname: str
    node: ast.AST
    kind: str  # class | def | async def


def definitions(path: str) -> list[Def]:
    tree = ast.parse((ROOT / path).read_text(encoding="utf-8-sig"))
    found: list[Def] = []
    seen: dict[str, int] = {}

    def walk(node: ast.AST, prefix: str) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                name = prefix + child.name
                seen[name] = seen.get(name, 0) + 1
                if seen[name] > 1:  # same name defined twice in one scope (property setter, if/else)
                    name = f"{name}#{seen[name]}"
                kind = "class" if isinstance(child, ast.ClassDef) else ("async def" if isinstance(child, ast.AsyncFunctionDef) else "def")
                found.append(Def(path, name, child, kind))
                walk(child, name + ".")
            else:
                walk(child, prefix)

    walk(tree, "")
    return found
