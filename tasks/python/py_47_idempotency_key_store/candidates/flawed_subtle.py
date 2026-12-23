class IdempotencyStore:
    def __init__(self) -> None: self._seen = {}
    def run(self, key: str, payload: dict, fn):
        if key in self._seen: return self._seen[key], True  # BUG: ignores payload mismatch!
        res = fn(payload); self._seen[key] = res; return res, False
