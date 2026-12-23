from modpkg.trunc import truncate_bytes
def test_no_replacement_char():
    res = truncate_bytes('ab😀cd', 4)
    assert '\ufffd' not in res and len(res.encode('utf-8')) <= 4 and res == 'ab'
