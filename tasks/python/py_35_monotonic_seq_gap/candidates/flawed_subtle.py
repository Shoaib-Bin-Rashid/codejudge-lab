def find_gaps(seq: list[int]) -> list[int]:
    if not seq: return []
    return [seq[i] + 1 for i in range(len(seq) - 1) if seq[i+1] - seq[i] > 1]  # BUG: unsorted/multi-gap fails!
