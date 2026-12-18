import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
LRUTTLCache = mod.LRUTTLCache


def test_basic_put_get_and_lru_eviction():
    c = LRUTTLCache(2)
    c.put("a", 1, ttl=10, now=0)
    c.put("b", 2, ttl=10, now=1)
    assert c.get("a", now=2) == 1  # a is now MRU, b is LRU
    c.put("c", 3, ttl=10, now=3)
    assert c.get("b", now=3) is None
    assert c.get("a", now=3) == 1
    assert c.get("c", now=3) == 3


def test_exact_ttl_expiration_boundary():
    c = LRUTTLCache(2)
    c.put("k", "v", ttl=5.0, now=10.0)
    assert c.get("k", now=14.999) == "v"
    assert c.get("k", now=15.0) is None
    assert c.size(now=15.0) == 0


def test_peek_does_not_refresh_recency():
    c = LRUTTLCache(2)
    c.put("a", 1, ttl=100, now=0)
    c.put("b", 2, ttl=100, now=1)
    assert c.peek("a", now=2) == 1  # MUST keep 'a' as LRU
    c.put("c", 3, ttl=100, now=3)
    assert c.get("a", now=3) is None
    assert c.get("b", now=3) == 2


def test_expired_entry_purged_before_evicting_live_lru():
    c = LRUTTLCache(2)
    c.put("live_old", 1, ttl=100, now=0)
    c.put("short_new", 2, ttl=2, now=1)  # expires at t=3, even though MRU
    c.put("third", 3, ttl=100, now=5)    # at t=5 short_new is expired -> live_old MUST survive!
    assert c.get("live_old", now=5) == 1
    assert c.get("third", now=5) == 3
    assert c.get("short_new", now=5) is None


def test_update_existing_key_refreshes_ttl_and_recency():
    c = LRUTTLCache(2)
    c.put("a", 1, ttl=5, now=0)
    c.put("b", 2, ttl=50, now=1)
    c.put("a", 10, ttl=50, now=4)
    c.put("c", 3, ttl=50, now=5)
    assert c.get("a", now=6) == 10
    assert c.get("b", now=6) is None


def test_size_excludes_expired():
    c = LRUTTLCache(3)
    c.put("x", 1, ttl=2, now=0)
    c.put("y", 2, ttl=10, now=0)
    assert c.size(now=3) == 1


def test_none_value_distinguishable_or_stored_cleanly():
    c = LRUTTLCache(2)
    c.put("k", 0, ttl=10, now=0)
    assert c.get("k", now=1) == 0


def test_invalid_capacity_or_ttl():
    with pytest.raises(ValueError):
        LRUTTLCache(0)
    c = LRUTTLCache(2)
    with pytest.raises(ValueError):
        c.put("a", 1, ttl=0, now=0)
