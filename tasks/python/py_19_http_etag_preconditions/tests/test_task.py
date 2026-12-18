from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
strong_match = mod.strong_match
weak_match = mod.weak_match
evaluate_preconditions = mod.evaluate_preconditions


def test_strong_rejects_weak_etags():
    assert strong_match('"v1"', '"v1"') is True
    assert strong_match('W/"v1"', '"v1"') is False
    assert strong_match('W/"v1"', 'W/"v1"') is False


def test_weak_accepts_weak_and_strong():
    assert weak_match('W/"v1"', '"v1"') is True
    assert weak_match('W/"v1"', 'W/"v1"') is True
    assert weak_match('"v1"', '"v2"') is False


def test_if_match_rejects_weak_etag_with_412():
    assert evaluate_preconditions("PUT", 'W/"v1"', if_match='W/"v1"') == 412
    assert evaluate_preconditions("PUT", '"v1"', if_match='W/"v1"') == 412
    assert evaluate_preconditions("PUT", '"v1"', if_match='"v1"') == 200


def test_if_none_match_returns_304_on_get_and_412_on_put():
    assert evaluate_preconditions("GET", '"v1"', if_none_match='W/"v1"') == 304
    assert evaluate_preconditions("HEAD", '"v1"', if_none_match='"v1"') == 304
    assert evaluate_preconditions("PUT", '"v1"', if_none_match='"v1"') == 412
    assert evaluate_preconditions("PUT", None, if_none_match="*") == 200
    assert evaluate_preconditions("PUT", '"v1"', if_none_match="*") == 412


def test_etag_containing_comma_inside_quotes():
    assert evaluate_preconditions("PUT", '"a,b"', if_match='"x", "a,b"') == 200


def test_if_match_wildcard_on_missing_resource():
    assert evaluate_preconditions("PATCH", None, if_match="*") == 412
    assert evaluate_preconditions("PATCH", '"v1"', if_match="*") == 200


def test_if_match_evaluated_before_if_none_match():
    assert evaluate_preconditions("GET", '"v2"', if_match='"v1"', if_none_match='"v2"') == 412


def test_no_headers_proceeds():
    assert evaluate_preconditions("GET", '"v1"') == 200
