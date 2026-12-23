class BoundedQueue:
    def __init__(self, cap: int): self._cap = cap; self._buf = []
    def push(self, x):
        if len(self._buf) < self._cap: self._buf.append(x)  # BUG: drops NEWEST instead of OLDEST!
    def pop(self): return self._buf.pop(0) if self._buf else None
    def items(self): return list(self._buf)
