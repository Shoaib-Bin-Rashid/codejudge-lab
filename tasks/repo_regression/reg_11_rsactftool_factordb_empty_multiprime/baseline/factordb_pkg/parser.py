def extract_nontrivial_factors(n: int, raw_factors: list[int] | None) -> list[int]:
    p = int(raw_factors[0])
    q = int(raw_factors[1])
    if p * q == n:
        return [p, q]
    return []
