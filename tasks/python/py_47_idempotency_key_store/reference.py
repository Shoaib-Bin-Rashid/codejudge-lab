import hashlib, json
class IdempotencyStore:
    def __init__(self) -> None: self._seen: dict[str, tuple[str, object]] = {}
    def run(self, key: str, payload: dict, fn):
        fp = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
        if key in self._seen:
            old_fp, res = self._seen[key]
            if old_fp != fp: raise ValueError('idempotency payload mismatch')
            return res, True
        res = fn(payload)
        self._seen[key] = (fp, res)
        return res, False
