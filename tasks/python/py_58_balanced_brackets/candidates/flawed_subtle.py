def is_balanced(s: str) -> bool:
    return s.count('(') == s.count(')') and s.count('[') == s.count(']') and s.count('{') == s.count('}')  # BUG: ignores nesting order!
