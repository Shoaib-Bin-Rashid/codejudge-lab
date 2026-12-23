def lower_bound(arr: list[int], target: int) -> int:
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target: return mid  # BUG: not guaranteed leftmost!
        elif arr[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return lo
