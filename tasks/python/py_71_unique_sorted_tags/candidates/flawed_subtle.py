def normalize_tags(tags: list[str]) -> list[str]:
    return sorted(set(tags))  # BUG: skips strip/lower/empty filter!
