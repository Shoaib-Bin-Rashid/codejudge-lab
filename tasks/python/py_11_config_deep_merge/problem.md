# Task py_11: Immutable Hierarchical Config Deep Merge

## Problem Statement
Implement `deep_merge_config(base: dict, override: dict) -> dict`:
1. **Recursive Dict Merge:** When both `base[k]` and `override[k]` are `dict`, merge them recursively.
2. **Directive Dicts in `override`:**
   - `{"__delete__": True}`: removes key `k` from the merged result (even if `base[k]` was a dict/list/scalar).
   - `{"__append__": [...]}`: if `base.get(k)` is a `list`, returns a new list `base[k] + override[k]["__append__"]`; otherwise uses a copy of `override[k]["__append__"]`.
   - A dict is a directive only if the directive key is its **only** key and, for `__delete__`, the value is exactly `True`
     (for `__append__`, the value is a `list`). Anything else, e.g. `{"__delete__": False}`, is an ordinary dict value.
   - `{"__delete__": True}` for a key that is not in `base` is a no-op (the key is simply absent from the result).
3. **Default List Semantics:** Plain lists in `override` REPLACE lists in `base` (not concatenated).
   In every other case (scalar over dict, dict over scalar, type changes, key only in `override`) the `override`
   value replaces the `base` value. Keys present only in `base` are kept unchanged.
4. **Strict Immutability:** Mutating any nested dict or list in the returned result MUST NOT mutate `base` or `override` (and vice versa).

## Example
```python
base = {"db": {"host": "h", "port": 5432}, "tags": ["a"], "plugins": ["auth"], "legacy": 1, "keep": 1}
override = {
    "db": {"port": 6432},
    "tags": ["c"],
    "plugins": {"__append__": ["audit"]},
    "legacy": {"__delete__": True},
    "keep": {"__delete__": False},
}
deep_merge_config(base, override)
# {"db": {"host": "h", "port": 6432}, "tags": ["c"], "plugins": ["auth", "audit"], "keep": {"__delete__": False}}
```
