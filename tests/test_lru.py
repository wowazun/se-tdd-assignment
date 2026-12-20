from cache_manager.cache import Cache
from cache_manager.eviction.lru import Lru


def test_get_changes_eviction_order():
    lru = Lru()
    cache = Cache(3, lru)
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.get("key1")
    cache.put("key4", "value4")
    assert cache.get("key2") is None
    assert cache.get("key1") == "value1"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"


def test_put_changes_eviction_order():
    lru = Lru()
    cache = Cache(3, lru)
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.put("key4", "value4")
    assert cache.get("key1") is None
    assert cache.get("key2") == "value2"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"


def test_replace_repeatedly_when_over_capacity_by_lru():
    lru = Lru()
    cache = Cache(3, lru)

    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.get("key2")
    cache.put("key4", "value4")
    assert cache.get("key1") is None
    assert cache.get("key2") == "value2"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"
    cache.get("key2")
    cache.put("key5", "value5")
    assert cache.get("key3") is None
    assert cache.get("key5") == "value5"


def test_orverwrite_changes_eviction_order():
    lru = Lru()
    cache = Cache(3, lru)
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.put("key1", "new_value1")
    cache.put("key4", "value4")
    assert cache.get("key2") is None
    assert cache.get("key1") == "new_value1"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"
