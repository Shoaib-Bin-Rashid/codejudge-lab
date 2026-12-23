def escape_like(term: str, esc: str = '\\') -> str:
    if len(esc) != 1: raise ValueError('bad esc')
    out = []
    for ch in term:
        if ch in (esc, '%', '_'): out.append(esc)
        out.append(ch)
    return ''.join(out)
