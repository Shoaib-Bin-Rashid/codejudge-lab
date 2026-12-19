import math
from rsa_crt.crt import chinese_remainder

def _icbrt(val: int) -> int:
    lo, hi = 0, 1
    while hi ** 3 < val:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 3 < val:
            lo = mid + 1
        else:
            hi = mid
    return lo

def hastads_recover_cube(moduli: list[int], ciphertexts: list[int]) -> int:
    combined = chinese_remainder(moduli, ciphertexts)
    return _icbrt(combined)
