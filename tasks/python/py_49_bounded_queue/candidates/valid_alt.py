class BoundedQueue:
    def __init__(self, cap: int):
        if cap <= 0: raise ValueError('cap')
        self._cap = cap; self._buf = []
    def push(self, x):
        if len(self._buf) == self._cap: self._buf.pop(0)
        self._buf.append(x)
    def pop(self): return self._buf.pop(0) if self._buf else None
    def items(self): return list(self._buf)
