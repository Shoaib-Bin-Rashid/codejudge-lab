#!/usr/bin/env python3
"""Compare a freshly generated results/summary.json with the committed one.

Usage: python3 runner/compare_results.py <committed.json> <regenerated.json>

Timings and timestamps are ignored. For every (task, variant) the pass/fail outcome, the
passed/failed test counts and the names of the failed tests must be identical.

One documented exception: several flawed C++ solutions rely on undefined behaviour (signed
overflow, double free), so the exact set of checks they fail can differ between compilers.
For the `flawed_subtle` variant of C++ tasks only the pass/fail outcome is compared; a
difference in counts or names is printed as a note and does not fail the comparison.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def _index(path: Path) -> dict[tuple[str, str], dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return {(r["task_id"], r["variant"]): r for r in data["results"]}


def compare(committed: Path, regenerated: Path) -> tuple[list[str], list[str]]:
    a, b = _index(committed), _index(regenerated)
    errors: list[str] = []
    notes: list[str] = []
    for key in sorted(set(a) | set(b)):
        if key not in a or key not in b:
            errors.append(f"{key}: present in only one file")
            continue
        ra, rb = a[key], b[key]
        if ra["actual_pass"] != rb["actual_pass"]:
            errors.append(f"{key}: actual_pass {ra['actual_pass']} != {rb['actual_pass']}")
            continue
        detail_a = (ra["passed_tests"], ra["failed_tests"], sorted(ra.get("failed_test_names", [])))
        detail_b = (rb["passed_tests"], rb["failed_tests"], sorted(rb.get("failed_test_names", [])))
        if detail_a != detail_b:
            msg = f"{key}: committed {detail_a} != regenerated {detail_b}"
            if ra["language"] == "cpp" and key[1] == "flawed_subtle":
                notes.append(msg)
            else:
                errors.append(msg)
    return errors, notes


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    errors, notes = compare(Path(argv[1]), Path(argv[2]))
    for n in notes:
        print(f"NOTE (C++ flawed solution, compiler-dependent): {n}")
    for e in errors:
        print(f"MISMATCH: {e}", file=sys.stderr)
    print(f"compare_results: {len(errors)} mismatch(es), {len(notes)} note(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
