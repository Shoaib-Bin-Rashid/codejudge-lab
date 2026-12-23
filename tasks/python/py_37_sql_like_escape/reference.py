def escape_like(term: str, esc: str = '\\') -> str:
    if len(esc) != 1: raise ValueError('single char escape required')
    return term.replace(esc, esc + esc).replace('%', esc + '%').replace('_', esc + '_')
