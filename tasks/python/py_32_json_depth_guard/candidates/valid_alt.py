import json
def parse_json_bounded(raw: str, max_depth: int = 8):
    data = json.loads(raw)
    stack = [(data, 0)]
    while stack:
        cur, d = stack.pop()
        if isinstance(cur, (dict, list)):
            nd = d + 1
            if nd > max_depth: raise ValueError('too deep')
            vals = cur.values() if isinstance(cur, dict) else cur
            for v in vals: stack.append((v, nd))
    return data
