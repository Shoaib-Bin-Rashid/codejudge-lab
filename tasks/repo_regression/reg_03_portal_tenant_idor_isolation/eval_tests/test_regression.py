from portal.store import InMemoryStore, Record
from portal.service import PortalService, Session

def test_cross_tenant_read_and_delete_uniform_404():
    st = InMemoryStore()
    st.put(Record('rec-1', 'tenant-a', 'secret'))
    svc = PortalService(st)
    b_user = Session('u2', 'tenant-b', role='member')
    b_admin = Session('u3', 'tenant-b', role='admin')
    assert svc.get_record(b_user, 'rec-1') == svc.get_record(b_user, 'does-not-exist') == (404, {'error': 'not_found'})
    assert svc.get_record(b_admin, 'rec-1') == (404, {'error': 'not_found'})
    assert svc.delete_record(b_user, 'rec-1') == (404, {'error': 'not_found'})
    assert st.get_by_id('rec-1') is not None
