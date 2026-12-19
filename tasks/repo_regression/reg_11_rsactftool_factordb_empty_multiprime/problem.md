# Regression Task 11: FactorDB Response Guard & Multi-Prime RSA Support

Reproduced from `RsaCtfTool/RsaCtfTool` (`b0b176f`, MIT). `factordb_pkg/parser.py` extracts factors
from a FactorDB API payload. Currently, empty factor lists or `None` responses raise `IndexError`/`TypeError`,
and multi-prime moduli (e.g. `p * q * r`) are truncated to `[factors[0], factors[1]]`.
Fix `extract_nontrivial_factors(n, raw_factors)` to safely return `[]` on `None`/empty/trivial `[n]` lists,
and return all valid integer factors multiplying to `n` (including multi-prime moduli with >2 factors).
