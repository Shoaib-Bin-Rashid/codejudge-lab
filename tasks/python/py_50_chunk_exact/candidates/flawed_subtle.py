def chunk_list(items: list, size: int) -> list[list]:
    return [items[i:i+size] for i in range(0, len(items) - size + 1, size)]  # BUG: drops trailing partial chunk!
