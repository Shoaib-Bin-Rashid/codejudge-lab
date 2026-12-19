1. Return `[]` cleanly when `raw_factors` is `None`, empty `[]`, or contains only `[n]`.
2. Preserve all prime factors for multi-prime RSA (`len >= 3`) when their product equals `n`.
3. Reject corrupted factor lists whose product != `n` or containing `<= 1` by returning `[]`.
4. `factordb_pkg/format_util.py` must remain unaffected.
