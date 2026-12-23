def is_balanced(s: str) -> bool:
    m = {'(': ')', '[': ']', '{': '}'}
    stack = []
    for c in s:
        if c in m: stack.append(m[c])
        elif c in m.values():
            if not stack or stack.pop() != c: return False
    return len(stack) == 0
