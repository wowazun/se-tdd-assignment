from cache_manager.cache import Cache


def test_get_nonexistent_key():
    cache = Cache()
    assert cache.get("key") is None


def test_put_and_get_value():
    cache = Cache()
    cache.put("key", "value")
    assert cache.get("key") == "value"


def test_overwrite_value():
    cache = Cache()
    cache.put("key", "value1")
    cache.put("key", "value2")
    assert cache.get("key") == "value2"
