def normalize_tags(tags: list[str]) -> list[str]:
    seen = set()
    for t in tags:
        s = (t or '').strip().lower()
        if s: seen.add(s)
    return sorted(seen)
