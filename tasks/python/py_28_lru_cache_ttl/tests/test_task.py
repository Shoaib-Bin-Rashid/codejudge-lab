from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
TTLCache = _mod.TTLCache
def test_put_get():
    c = TTLCache(2, 10)
    c.put("a", 1, 0)
    assert c.get("a", 5) == 1
def test_miss():
    c = TTLCache(2, 10)
    assert c.get("missing", 0) is None
def test_evict_oldest():
    c = TTLCache(2, 10)
    c.put("a", 1, 0); c.put("b", 2, 1); c.put("c", 3, 2)
    assert c.get("a", 3) is None and c.get("c", 3) == 3
def test_overwrite():
    c = TTLCache(2, 10)
    c.put("a", 1, 0); c.put("a", 2, 1)
    assert c.get("a", 2) == 2
def test_exact_ttl_boundary_expired():
    c = TTLCache(2, 10)
    c.put("a", 1, 0)
    assert c.get("a", 10) is None
def test_lru_touch_updates_recency():
    c = TTLCache(2, 10)
    c.put("a", 1, 0); c.put("b", 2, 1)
    assert c.get("a", 2) == 1
    c.put("c", 3, 3)
    assert c.get("a", 4) == 1 and c.get("b", 4) is None
