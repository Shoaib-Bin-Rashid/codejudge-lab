from hints_pkg.hex_util import to_hex_preview

def test_hex_preview():
    assert to_hex_preview(b'\xde\xad') == 'de ad'
