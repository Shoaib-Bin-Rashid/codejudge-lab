import hashlib, json
class IdempotencyStore:
    def __init__(self) -> None: self._log = {}
    def run(self, key: str, payload: dict, fn):
        sig = hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
        if key in self._log:
            prev_sig, val = self._log[key]
            if prev_sig != sig: raise ValueError('conflict')
            return val, True
        val = fn(payload)
        self._log[key] = (sig, val)
        return val, False
