def parse_range(hdr: str, total: int) -> tuple[int, int]:
    a, b = hdr.replace('bytes=', '').split('-')
    return (int(a), int(b) if b else total - 1)  # BUG: fails suffix & bounds!
