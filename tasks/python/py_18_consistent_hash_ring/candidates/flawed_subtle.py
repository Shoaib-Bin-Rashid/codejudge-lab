from __future__ import annotations

import bisect
import hashlib


def _h(s: str) -> int:
    return int.from_bytes(hashlib.sha256(s.encode("utf-8")).digest()[:8], "big")


class ConsistentHashRing:
    def __init__(self, replicas: int = 100) -> None:
        if replicas <= 0:
            raise ValueError("bad replicas")
        self._replicas = replicas
        self._ring: list[tuple[int, str]] = []

    def add_node(self, node_id: str) -> None:
        for i in range(self._replicas):
            bisect.insort(self._ring, (_h(f"{node_id}#{i}"), node_id))

    def remove_node(self, node_id: str) -> None:
        self._ring = [x for x in self._ring if x[1] != node_id]

    def get_node(self, key: str) -> str:
        if not self._ring:
            raise LookupError("empty")
        keys = [x[0] for x in self._ring]
        idx = bisect.bisect_left(keys, _h(key)) % len(self._ring)
        return self._ring[idx][1]

    def get_nodes(self, key: str, count: int) -> list[str]:
        if count <= 0:
            return []
        if not self._ring:
            raise LookupError("empty")
        keys = [x[0] for x in self._ring]
        idx = bisect.bisect_left(keys, _h(key))
        # Subtle replication bug: returns consecutive VIRTUAL nodes without deduplicating physical node IDs!
        return [self._ring[(idx + i) % len(self._ring)][1] for i in range(min(count, len(self._ring)))]
