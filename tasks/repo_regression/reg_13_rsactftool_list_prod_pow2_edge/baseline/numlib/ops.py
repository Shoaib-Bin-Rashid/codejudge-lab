def list_prod(xs: list[int]) -> int:
    if not xs:
        return 1
    return xs[0] * list_prod(xs[1:])

def is_pow2(n: int) -> bool:
    return (n & (n - 1)) == 0
