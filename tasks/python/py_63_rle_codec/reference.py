def rle_encode(s: str) -> list[tuple[str, int]]:
    if not s: return []
    out = []; cur, cnt = s[0], 1
    for ch in s[1:]:
        if ch == cur: cnt += 1
        else: out.append((cur, cnt)); cur, cnt = ch, 1
    out.append((cur, cnt))
    return out
