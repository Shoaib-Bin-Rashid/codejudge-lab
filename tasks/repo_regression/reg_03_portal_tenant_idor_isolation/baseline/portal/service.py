from __future__ import annotations
from dataclasses import dataclass
from portal.store import InMemoryStore

@dataclass(frozen=True)
class Session:
    user_id: str
    tenant_id: str
    role: str = 'member'

class PortalService:
    def __init__(self, store: InMemoryStore) -> None:
        self.store = store

    def get_record(self, session: Session, record_id: str) -> tuple[int, dict]:
        rec = self.store.get_by_id(record_id)
        if rec is None:
            return 404, {'error': 'not_found'}
        return 200, {'record_id': rec.record_id, 'tenant_id': rec.tenant_id, 'note': rec.note}

    def delete_record(self, session: Session, record_id: str) -> tuple[int, dict]:
        if not self.store.delete_by_id(record_id):
            return 404, {'error': 'not_found'}
        return 200, {'deleted': record_id}
