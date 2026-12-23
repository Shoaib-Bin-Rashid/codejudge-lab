def parse_range(hdr: str, total: int) -> tuple[int, int]:
    if not hdr.startswith('bytes=') or total <= 0: raise ValueError('bad')
    body = hdr[6:].strip()
    if '-' not in body: raise ValueError('no dash')
    a, b = body.split('-', 1)
    if not a and not b: raise ValueError('empty')
    if not a:
        cnt = int(b)
        if cnt <= 0: raise ValueError('cnt')
        return (max(0, total - cnt), total - 1)
    lo = int(a); hi = (total - 1) if not b else min(total - 1, int(b))
    if lo < 0 or lo > hi or lo >= total: raise ValueError('oob')
    return (lo, hi)
