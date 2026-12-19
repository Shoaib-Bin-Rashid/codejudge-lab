from portal.store import InMemoryStore, Record
from portal.service import PortalService, Session
from portal.csv_util import safe_csv_cell

def test_same_tenant_crud_and_csv():
    st = InMemoryStore()
    st.put(Record('r1', 'tenant-a', 'ok'))
    svc = PortalService(st)
    a = Session('u1', 'tenant-a')
    assert svc.get_record(a, 'r1')[0] == 200
    assert svc.delete_record(a, 'r1') == (200, {'deleted': 'r1'})
    assert safe_csv_cell(' =CMD()').startswith("'")
