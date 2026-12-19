# Regression Task 14: Duplicate-Modulus Masking in Shared-Factor Detection

Reproduced from `RsaCtfTool/RsaCtfTool` (`b0b176f`, MIT). `gcd_pkg/finder.py` computes shared prime
factors across a list of RSA moduli using `prod = math.prod(moduli)` and `g = math.gcd(n, prod // n)`.
When the input contains duplicate moduli (e.g. `[p*q, p*q, p*r]`), `prod // n` still contains a full copy
of `n`, making `g == n` and skipping the real nontrivial factor `p` shared with `p*r`.
Fix `find_shared_factors(moduli)` so duplicates never mask shared primes, while returning a dict mapping
each factored modulus `n` to `(p, n // p)` with `1 < p < n`.
