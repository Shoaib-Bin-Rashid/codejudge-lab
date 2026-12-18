import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
NDJSONFramer = mod.NDJSONFramer


def test_basic_multiline_feed():
    f = NDJSONFramer()
    res = f.feed(b'{"a":1}\n{"b":2}\r\n')
    assert res == [{"a": 1}, {"b": 2}]
    assert f.finish() == []


def test_split_json_across_chunks():
    f = NDJSONFramer()
    assert f.feed(b'{"msg":"hel') == []
    assert f.feed(b'lo"}\n{"n":') == [{"msg": "hello"}]
    assert f.feed(b'42}') == []
    assert f.finish() == [{"n": 42}]


def test_multibyte_utf8_split_across_chunk_boundary():
    # Euro sign '€' is 3 UTF-8 bytes: \xe2\x82\xac — split mid-character across two chunks!
    raw = '{"currency":"€"}\n'.encode("utf-8")
    split_at = raw.index(b"\xe2") + 1
    f = NDJSONFramer()
    assert f.feed(raw[:split_at]) == []
    assert f.feed(raw[split_at:]) == [{"currency": "\u20ac"}]


def test_oversized_unterminated_chunk_rejected_immediately():
    f = NDJSONFramer(max_line_bytes=16)
    with pytest.raises(ValueError):
        f.feed(b'{"key":"this_is_way_longer_than_16_bytes_with_no_newline"}')


def test_oversized_terminated_line_rejected():
    f = NDJSONFramer(max_line_bytes=10)
    with pytest.raises(ValueError):
        f.feed(b'{"k":"1234567890"}\n')


def test_blank_lines_ignored():
    f = NDJSONFramer()
    assert f.feed(b'\n  \r\n{"ok":true}\n\n') == [{"ok": True}]


def test_malformed_json_raises_value_error():
    f = NDJSONFramer()
    with pytest.raises(ValueError):
        f.feed(b'{bad json}\n')


def test_invalid_max_line_bytes_raises():
    with pytest.raises(ValueError):
        NDJSONFramer(0)
