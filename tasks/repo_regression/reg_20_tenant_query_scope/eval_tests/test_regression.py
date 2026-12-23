from modpkg.repo import get_doc
def test_cross_tenant_blocked():
    docs = {'d1': {'tenant': 'tA', 'val': 1}}
    assert get_doc(docs, 'tB', 'd1') is None
    assert get_doc(docs, 'tA', 'd1') == {'tenant': 'tA', 'val': 1}
