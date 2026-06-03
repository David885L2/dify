from core.helper.lru_cache import LRUCache


def test_put_and_get():
    cache = LRUCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    assert cache.get("b") == 2


def test_get_missing_key_returns_none():
    cache = LRUCache(capacity=2)
    assert cache.get("nonexistent") is None


def test_eviction_when_capacity_exceeded():
    cache = LRUCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)  # should evict "a"
    assert cache.get("a") is None
    assert cache.get("b") == 2
    assert cache.get("c") == 3


def test_access_refreshes_order():
    cache = LRUCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")  # access "a" to refresh it
    cache.put("c", 3)  # should evict "b" (least recently used)
    assert cache.get("a") == 1
    assert cache.get("b") is None
    assert cache.get("c") == 3


def test_overwrite_existing_key():
    cache = LRUCache(capacity=2)
    cache.put("a", 1)
    cache.put("a", 10)
    assert cache.get("a") == 10
    assert len(cache.cache) == 1


def test_capacity_one():
    cache = LRUCache(capacity=1)
    cache.put("a", 1)
    assert cache.get("a") == 1
    cache.put("b", 2)
    assert cache.get("a") is None
    assert cache.get("b") == 2


def test_overwrite_does_not_evict():
    cache = LRUCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)  # overwrite, should NOT evict "b"
    assert cache.get("b") == 2
    assert cache.get("a") == 10
