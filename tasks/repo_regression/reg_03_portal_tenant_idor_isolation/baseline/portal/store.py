from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Record:
    record_id: str
    tenant_id: str
    note: str

class InMemoryStore:
    def __init__(self) -> None:
        self._rows: dict[str, Record] = {}
    def put(self, rec: Record) -> None:
        self._rows[rec.record_id] = rec
    def get_by_id(self, record_id: str) -> Record | None:
        return self._rows.get(record_id)
    def delete_by_id(self, record_id: str) -> bool:
        return self._rows.pop(record_id, None) is not None
