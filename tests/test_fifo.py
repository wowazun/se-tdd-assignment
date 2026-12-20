from cache_manager.cache import Cache


def test_replace_oldest_when_over_capacity():
    cache = Cache(3)
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.put("key4", "value4")
    assert cache.get("key1") is None
    assert cache.get("key2") == "value2"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"


def test_overwrite_not_change_eviction_order():
    cache = Cache(3)
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.put("key2", "new_value2")
    cache.put("key4", "value4")
    assert cache.get("key1") is None
    assert cache.get("key2") == "new_value2"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"
