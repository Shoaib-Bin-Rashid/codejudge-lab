# Task py_15: Atomic Unified-Diff Hunk Applier

## Problem Statement
Implement `apply_unified_patch(original: list[str], hunks: list[dict]) -> list[str]` where each hunk is:
```python
{
    "old_start": int,        # 1-based line number in original (0 allowed only when inserting into empty file)
    "lines": list[str],      # each line starts with ' ' (context), '-' (delete), or '+' (add)
}
```
The first character of each hunk line is the operation and the rest of the string is the line content.
Starting at original line `old_start`, each `' '` line keeps and each `'-'` line removes the next original line, in order;
each `'+'` line inserts its content at the current position. Original lines not covered by any hunk are copied unchanged.
Returns a new list.

## Requirements & Edge Cases
1. **Context & Deletion Verification:** Every `' '` and `'-'` line in a hunk MUST match the exact line at the expected position in `original`. Any mismatch or out-of-bounds reference MUST raise `ValueError`.
2. **Multi-Hunk Offset Tracking:** Earlier hunks that add/remove lines shift line numbers for later hunks - `old_start` is ALWAYS relative to `original`!
3. **Overlap / Out-of-Order Hunks:** Hunks MUST be non-overlapping and ordered by `old_start`; overlapping hunks MUST raise `ValueError`. A hunk overlaps when its `old_start` is not greater than the last original line consumed (`' '` or `'-'`) by the previous hunk; starting on the very next line is allowed.
4. **Atomicity & Immutability:** `original` MUST NEVER be mutated (even if hunk #2 fails after hunk #1 succeeded).
5. **Line Prefix Validation:** Any hunk line not starting with `' '`, `'-'`, or `'+'` (including an empty string) raises `ValueError`.
6. `old_start` must satisfy `1 <= old_start <= len(original) + 1` (`0` only when `original` is empty), else raise `ValueError`.
   An empty `hunks` list returns a copy of `original`.

## Examples
```python
apply_unified_patch(
    ["l1", "l2", "l3", "l4", "l5", "l6"],
    [
        {"old_start": 1, "lines": [" l1", "+new", " l2"]},
        {"old_start": 5, "lines": ["-l5", "+L5", " l6"]},   # 5 refers to "l5" in the original
    ],
)
# ["l1", "new", "l2", "l3", "l4", "L5", "l6"]

apply_unified_patch([], [{"old_start": 0, "lines": ["+first", "+second"]}])   # ["first", "second"]
apply_unified_patch(["1", "2", "3", "4"], [{"old_start": 1, "lines": [" 1", " 2"]}, {"old_start": 2, "lines": ["-2"]}])   # ValueError (overlap)
```
