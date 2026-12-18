# Failure Analysis — py_11_config_deep_merge

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Performs shallow `dict(base)` copy and `.extend()`, mutating caller-owned config dicts/lists in place (a classic production config contamination bug).
2. Checks `"__delete__" in v` without verifying `v["__delete__"] is True`, deleting keys when `__delete__: False`.

## Failing Benchmark Tests
- `test_append_directive_extends_without_mutating_base`
- `test_delete_directive_only_on_true`
- `test_deep_immutability_of_inputs`
