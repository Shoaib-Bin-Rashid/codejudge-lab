from __future__ import annotations

import bisect
import hashlib


def _hash64(text: str) -> int:
    return int.from_bytes(hashlib.sha256(text.encode("utf-8")).digest()[:8], "big")


class ConsistentHashRing:
    def __init__(self, replicas: int = 100) -> None:
        if replicas <= 0:
            raise ValueError("replicas must be > 0")
        self._replicas = replicas
        self._nodes: set[str] = set()
        self._ring_keys: list[int] = []
        self._ring_map: dict[int, str] = {}

    def add_node(self, node_id: str) -> None:
        if node_id in self._nodes:
            return
        self._nodes.add(node_id)
        for i in range(self._replicas):
            h = _hash64(f"{node_id}#{i}")
            while h in self._ring_map:
                h = (h + 1) & ((1 << 64) - 1)
            self._ring_map[h] = node_id
            bisect.insort(self._ring_keys, h)

    def remove_node(self, node_id: str) -> None:
        if node_id not in self._nodes:
            return
        self._nodes.remove(node_id)
        self._ring_map = {h: n for h, n in self._ring_map.items() if n != node_id}
        self._ring_keys = sorted(self._ring_map.keys())

    def get_node(self, key: str) -> str:
        if not self._ring_keys:
            raise LookupError("ring is empty")
        h = _hash64(key)
        idx = bisect.bisect_left(self._ring_keys, h)
        if idx == len(self._ring_keys):
            idx = 0
        return self._ring_map[self._ring_keys[idx]]

    def get_nodes(self, key: str, count: int) -> list[str]:
        if count <= 0:
            return []
        if not self._ring_keys:
            raise LookupError("ring is empty")
        target = min(count, len(self._nodes))
        h = _hash64(key)
        idx = bisect.bisect_left(self._ring_keys, h)
        out: list[str] = []
        seen: set[str] = set()
        n = len(self._ring_keys)
        for offset in range(n):
            node = self._ring_map[self._ring_keys[(idx + offset) % n]]
            if node not in seen:
                seen.add(node)
                out.append(node)
                if len(out) == target:
                    break
        return out
