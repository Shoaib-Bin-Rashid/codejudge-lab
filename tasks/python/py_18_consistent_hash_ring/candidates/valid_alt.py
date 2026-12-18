from __future__ import annotations

import bisect
import hashlib


class ConsistentHashRing:
    def __init__(self, replicas: int = 100) -> None:
        if replicas <= 0:
            raise ValueError("replicas > 0 required")
        self.replicas = replicas
        self._members: set[str] = set()
        self._entries: list[tuple[int, str]] = []
        self._hashes: list[int] = []

    @staticmethod
    def _digest(s: str) -> int:
        return int.from_bytes(hashlib.sha256(s.encode("utf-8")).digest()[:8], "big")

    def _rebuild(self) -> None:
        pairs: list[tuple[int, str]] = []
        for node in sorted(self._members):
            for i in range(self.replicas):
                pairs.append((self._digest(f"{node}#{i}"), node))
        pairs.sort()
        self._entries = pairs
        self._hashes = [p[0] for p in pairs]

    def add_node(self, node_id: str) -> None:
        if node_id not in self._members:
            self._members.add(node_id)
            self._rebuild()

    def remove_node(self, node_id: str) -> None:
        if node_id in self._members:
            self._members.remove(node_id)
            self._rebuild()

    def get_node(self, key: str) -> str:
        if not self._entries:
            raise LookupError("empty ring")
        pos = bisect.bisect_left(self._hashes, self._digest(key)) % len(self._entries)
        return self._entries[pos][1]

    def get_nodes(self, key: str, count: int) -> list[str]:
        if count <= 0:
            return []
        if not self._entries:
            raise LookupError("empty ring")
        pos = bisect.bisect_left(self._hashes, self._digest(key)) % len(self._entries)
        picked: list[str] = []
        seen: set[str] = set()
        want = min(count, len(self._members))
        for step in range(len(self._entries)):
            node = self._entries[(pos + step) % len(self._entries)][1]
            if node not in seen:
                seen.add(node)
                picked.append(node)
                if len(picked) == want:
                    break
        return picked
