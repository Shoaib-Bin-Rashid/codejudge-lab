1. `chinese_remainder([3, 5, 7], [2, 3, 2])` returns `23` without `TypeError`.
2. Empty or mismatched-length `n_list`/`a_list` raise `ValueError` (never `IndexError`).
3. `hastads_recover_cube` recovers plaintext `m` from 3 cube ciphertexts.
