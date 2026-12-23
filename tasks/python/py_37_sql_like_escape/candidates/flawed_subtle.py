def escape_like(term: str, esc: str = '\\') -> str:
    return term.replace('%', esc + '%').replace('_', esc + '_')  # BUG: does not escape esc itself!
