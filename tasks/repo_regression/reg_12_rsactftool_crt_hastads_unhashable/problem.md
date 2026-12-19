# Regression Task 12: CRT Unhashable List & Hastad Length-Mismatch Guard

Reproduced from `RsaCtfTool/RsaCtfTool` (`b0b176f`, MIT). `rsa_crt/crt.py` passes a mutable `list` to
`@lru_cache`-decorated `cached_prod(values)`, raising `TypeError: unhashable type: 'list'` on every call.
Additionally, `rsa_crt/hastads.py` fails to validate empty or mismatched `(moduli, remainders)` inputs.
Fix `chinese_remainder(n_list, a_list)` to work cleanly on lists/tuples and raise `ValueError` on empty
or mismatched inputs, and keep `hastads_recover_cube` green.
