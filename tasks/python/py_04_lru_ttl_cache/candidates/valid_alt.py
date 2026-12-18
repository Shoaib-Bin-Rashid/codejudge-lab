from __future__ import annotations


class _Node:
    __slots__ = ("key", "val", "exp", "prev", "next")

    def __init__(self, key: str, val: object, exp: float) -> None:
        self.key = key
        self.val = val
        self.exp = exp
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUTTLCache:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._cap = capacity
        self._map: dict[str, _Node] = {}
        self._head = _Node("", None, 0.0)
        self._tail = _Node("", None, 0.0)
        self._head.next = self._tail
        self._tail.prev = self._head

    def _unlink(self, node: _Node) -> None:
        assert node.prev is not None and node.next is not None
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_mru(self, node: _Node) -> None:
        prev = self._tail.prev
        assert prev is not None
        prev.next = node
        node.prev = prev
        node.next = self._tail
        self._tail.prev = node

    def _evict_expired(self, now: float) -> None:
        dead = [n for n in self._map.values() if now >= n.exp]
        for n in dead:
            self._unlink(n)
            del self._map[n.key]

    def put(self, key: str, value: object, ttl: float, now: float) -> None:
        if ttl <= 0:
            raise ValueError("ttl must be positive")
        self._evict_expired(now)
        if key in self._map:
            node = self._map[key]
            node.val = value
            node.exp = now + ttl
            self._unlink(node)
            self._push_mru(node)
            return
        if len(self._map) >= self._cap:
            lru = self._head.next
            assert lru is not None and lru is not self._tail
            self._unlink(lru)
            del self._map[lru.key]
        node = _Node(key, value, now + ttl)
        self._map[key] = node
        self._push_mru(node)

    def get(self, key: str, now: float) -> object | None:
        node = self._map.get(key)
        if node is None:
            return None
        if now >= node.exp:
            self._unlink(node)
            del self._map[key]
            return None
        self._unlink(node)
        self._push_mru(node)
        return node.val

    def peek(self, key: str, now: float) -> object | None:
        node = self._map.get(key)
        if node is None:
            return None
        if now >= node.exp:
            self._unlink(node)
            del self._map[key]
            return None
        return node.val

    def size(self, now: float) -> int:
        self._evict_expired(now)
        return len(self._map)
