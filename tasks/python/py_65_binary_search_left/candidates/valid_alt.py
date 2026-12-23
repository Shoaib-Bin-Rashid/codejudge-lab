import bisect
def lower_bound(arr: list[int], target: int) -> int:
    return bisect.bisect_left(arr, target)
