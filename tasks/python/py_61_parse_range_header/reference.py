import re
def parse_range(hdr: str, total: int) -> tuple[int, int]:
    m = re.fullmatch(r'bytes=(\d*)-(\d*)', hdr.strip())
    if not m or total <= 0: raise ValueError('bad range')
    s, e = m.group(1), m.group(2)
    if not s and not e: raise ValueError('empty range')
    if not s:
        n = int(e)
        if n <= 0: raise ValueError('bad suffix')
        return (max(0, total - n), total - 1)
    start = int(s); end = total - 1 if not e else min(int(e), total - 1)
    if start > end or start >= total: raise ValueError('unsatisfiable')
    return (start, end)
