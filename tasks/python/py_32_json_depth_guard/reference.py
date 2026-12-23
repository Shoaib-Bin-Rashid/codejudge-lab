import json
def _depth(obj) -> int:
    if isinstance(obj, dict): return 1 + max((_depth(v) for v in obj.values()), default=0)
    if isinstance(obj, list): return 1 + max((_depth(v) for v in obj), default=0)
    return 0
def parse_json_bounded(raw: str, max_depth: int = 8):
    obj = json.loads(raw)
    if _depth(obj) > max_depth: raise ValueError('max depth exceeded')
    return obj
