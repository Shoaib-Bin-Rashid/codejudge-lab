from collections import deque
class BoundedQueue:
    def __init__(self, cap: int):
        if cap <= 0: raise ValueError('cap')
        self._q = deque(maxlen=cap)
    def push(self, x): self._q.append(x)
    def pop(self): return self._q.popleft() if self._q else None
    def items(self): return list(self._q)
