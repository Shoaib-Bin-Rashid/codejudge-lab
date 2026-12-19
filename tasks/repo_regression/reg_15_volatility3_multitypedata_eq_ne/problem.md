# Regression Task 15: `bytes` Subclass Equality (`__eq__` & `__ne__`) Metadata Integrity

Reproduced from `volatilityfoundation/volatility3` (`51f0a308`). `hints_pkg/format_hints.py` defines
`MultiTypeData(bytes)` carrying `encoding` and `show_hex` metadata. Two bugs exist:
1. `__eq__` compares `super() == super(MultiTypeData, other)` (comparing `super` proxy objects, which is
   always `False` even for identical `MultiTypeData` instances!).
2. Because `bytes` is a C built-in type, overriding only `__eq__` leaves inherited `bytes.__ne__` comparing
   raw bytes only — causing `a != b` to return `False` even when `a == b` is `False` (different `encoding`/`show_hex`)!
Fix both `__eq__` and `__ne__` while keeping `hints_pkg/hex_util.py` green.
