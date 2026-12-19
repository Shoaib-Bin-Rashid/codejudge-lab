import math

def find_shared_factors(moduli: list[int]) -> dict[int, tuple[int, int]]:
    if len(moduli) < 2:
        return {}
    total = math.prod(moduli)
    results: dict[int, tuple[int, int]] = {}
    for n in moduli:
        g = math.gcd(n, total // n)
        if 1 < g < n:
            results[n] = (min(g, n // g), max(g, n // g))
    return results
