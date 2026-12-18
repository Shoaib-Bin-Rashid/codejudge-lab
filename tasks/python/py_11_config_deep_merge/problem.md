# Task py_11: Immutable Hierarchical Config Deep Merge

## Problem Statement
Implement `deep_merge_config(base: dict, override: dict) -> dict`:
1. **Recursive Dict Merge:** When both `base[k]` and `override[k]` are `dict`, merge them recursively.
2. **Directive Dicts in `override`:**
   - `{"__delete__": True}`: removes key `k` from the merged result (even if `base[k]` was a dict/list/scalar).
   - `{"__append__": [...]}`: if `base.get(k)` is a `list`, returns a new list `base[k] + override[k]["__append__"]`; otherwise uses a copy of `override[k]["__append__"]`.
3. **Default List Semantics:** Plain lists in `override` REPLACE lists in `base` (not concatenated).
4. **Strict Immutability:** Mutating any nested dict or list in the returned result MUST NOT mutate `base` or `override` (and vice versa).
