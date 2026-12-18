# Task py_15: Atomic Unified-Diff Hunk Applier

## Problem Statement
Implement `apply_unified_patch(original: list[str], hunks: list[dict]) -> list[str]` where each hunk is:
```python
{
    "old_start": int,        # 1-based line number in original (0 allowed only when inserting into empty file)
    "lines": list[str],      # each line starts with ' ' (context), '-' (delete), or '+' (add)
}
```

## Requirements & Edge Cases
1. **Context & Deletion Verification:** Every `' '` and `'-'` line in a hunk MUST match the exact line at the expected position in `original`. Any mismatch or out-of-bounds reference MUST raise `ValueError`.
2. **Multi-Hunk Offset Tracking:** Earlier hunks that add/remove lines shift line numbers for later hunks — `old_start` is ALWAYS relative to `original`!
3. **Overlap / Out-of-Order Hunks:** Hunks MUST be non-overlapping and ordered by `old_start`; overlapping hunks MUST raise `ValueError`.
4. **Atomicity & Immutability:** `original` MUST NEVER be mutated (even if hunk #2 fails after hunk #1 succeeded).
5. **Line Prefix Validation:** Any hunk line not starting with `' '`, `'-'`, or `'+'` raises `ValueError`.
