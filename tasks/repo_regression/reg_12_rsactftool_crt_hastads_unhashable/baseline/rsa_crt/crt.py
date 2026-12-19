from functools import lru_cache

@lru_cache(maxsize=128)
def cached_prod(values):
    acc = 1
    for v in values:
        acc *= v
    return acc

def chinese_remainder(n_list: list[int], a_list: list[int]) -> int:
    prod = cached_prod(n_list)
    total = 0
    for i in range(len(n_list)):
        p = prod // n_list[i]
        total += a_list[i] * pow(p, -1, n_list[i]) * p
    return total % prod
