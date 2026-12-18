# Failure Analysis — py_15_diff_patch_applier

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Applies multi-hunk edits using raw `old_start` without adjusting for line insertions/deletions in earlier hunks, corrupting the target file on hunk #2.
2. Mutates the caller's `original` list in place, leaving partial corruption when hunk #2 fails.
3. Never verifies `' '` context lines, allowing patches to apply blindly to drifted files.

## Failing Benchmark Tests
- `test_multi_hunk_offset_shift_handled`
- `test_context_mismatch_rejected`
- `test_atomic_rollback_does_not_mutate_original_on_second_hunk_failure`
- `test_overlapping_hunks_rejected`
