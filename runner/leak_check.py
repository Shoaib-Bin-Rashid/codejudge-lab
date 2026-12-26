#!/usr/bin/env python3
"""Leak check: no file handed to a solver or reviewer may label its own defect.

Scanned files:
  - core tasks:  problem.md and candidates/* (valid_alt and flawed_subtle)
  - fixtures:    problem.md, acceptance_criteria.md and everything under baseline/

Two kinds of leak are reported:
  1. a code comment or docstring that names the defect (``# BUG: ...``,
     ``// FIXME``, "subtly flawed", ...);
  2. a statement that refers to the answer files (``reference.patch``,
     ``plausible_wrong``, ``flawed_subtle``, ...).
"""

from __future__ import annotations

import ast
import io
import re
import sys
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS_DIR = ROOT / "tasks"

# Words that label a defect when they appear in a comment or docstring.
LABEL_RE = re.compile(
    r"\b(bugs?|buggy|fixme|xxx|hack|flaw(?:ed|s)?|defect(?:s|ive)?|vulnerab\w*|subtle|subtly|"
    r"deliberate(?:ly)?|intentional(?:ly)?|wrong(?:ly)?|incorrect(?:ly)?)\b",
    re.IGNORECASE,
)
# Explicit marker forms, checked in statements as well as in code.
MARKER_RE = re.compile(r"(#|//)\s*(BUG|FIXME)\b|\bBUG\s*\d*\s*:")
# References to answer material that must never appear in a statement.
ANSWER_RE = re.compile(r"plausible_wrong|reference\.patch|valid_alt|flawed_subtle|solutions/|eval_tests/")

_C_COMMENT_RE = re.compile(r"//[^\n]*|/\*.*?\*/", re.DOTALL)


def _python_comments(text: str) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT:
                found.append((tok.start[0], tok.string))
        tree = ast.parse(text)
    except (tokenize.TokenError, SyntaxError, IndentationError):
        # Unparseable source: fall back to a plain line scan.
        return [(i, line[line.index("#"):]) for i, line in enumerate(text.splitlines(), 1) if "#" in line]
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            doc = ast.get_docstring(node, clean=False)
            if doc:
                found.append((getattr(node, "lineno", 1), doc))
    return found


def _c_style_comments(text: str) -> list[tuple[int, str]]:
    return [(text.count("\n", 0, m.start()) + 1, m.group(0)) for m in _C_COMMENT_RE.finditer(text)]


def find_code_labels(name: str, text: str) -> list[str]:
    """Return one message per comment/docstring in a source file that labels a defect."""
    comments = _python_comments(text) if name.endswith(".py") else _c_style_comments(text)
    problems = []
    for lineno, comment in comments:
        m = LABEL_RE.search(comment) or MARKER_RE.search(comment)
        if m:
            problems.append(f"{name}:{lineno}: defect label {m.group(0)!r} in comment")
    return problems


def find_statement_leaks(name: str, text: str) -> list[str]:
    """Return one message per answer reference or explicit defect marker in a statement."""
    problems = []
    for lineno, line in enumerate(text.splitlines(), 1):
        m = ANSWER_RE.search(line) or MARKER_RE.search(line)
        if m:
            problems.append(f"{name}:{lineno}: answer reference or defect marker {m.group(0)!r}")
    return problems


def _rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def scan_core_task(task_dir: Path) -> list[str]:
    problems = find_statement_leaks(_rel(task_dir / "problem.md"), (task_dir / "problem.md").read_text(encoding="utf-8"))
    cand_dir = task_dir / "candidates"
    if cand_dir.is_dir():
        for f in sorted(cand_dir.iterdir()):
            if f.is_file():
                problems += find_code_labels(_rel(f), f.read_text(encoding="utf-8"))
    return problems


def scan_fixture(task_dir: Path) -> list[str]:
    problems: list[str] = []
    for name in ("problem.md", "acceptance_criteria.md"):
        f = task_dir / name
        problems += find_statement_leaks(_rel(f), f.read_text(encoding="utf-8"))
    for f in sorted((task_dir / "baseline").rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts and f.suffix != ".pyc":
            text = f.read_text(encoding="utf-8", errors="replace")
            problems += find_code_labels(_rel(f), text)
    return problems


def scan_all(tasks_dir: Path = TASKS_DIR) -> list[str]:
    problems: list[str] = []
    for lang in ("python", "cpp", "typescript"):
        lang_dir = tasks_dir / lang
        if lang_dir.is_dir():
            for d in sorted(lang_dir.iterdir()):
                if d.is_dir() and not d.name.startswith(("_", ".")):
                    problems += scan_core_task(d)
    reg_dir = tasks_dir / "repo_regression"
    if reg_dir.is_dir():
        for d in sorted(reg_dir.iterdir()):
            if d.is_dir() and not d.name.startswith(("_", ".")):
                problems += scan_fixture(d)
    return problems


def main() -> int:
    problems = scan_all()
    for p in problems:
        print(f"LEAK: {p}", file=sys.stderr)
    print(f"leak check: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
