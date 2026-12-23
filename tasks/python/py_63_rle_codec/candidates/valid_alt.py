from itertools import groupby
def rle_encode(s: str) -> list[tuple[str, int]]:
    return [(ch, sum(1 for _ in grp)) for ch, grp in groupby(s)]
