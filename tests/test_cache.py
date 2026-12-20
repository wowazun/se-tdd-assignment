from cache_manager.cache import Cache


def test_get_nonexistent_key():
    cache = Cache(1)
    assert cache.get("key") is None


def test_put_and_get_value():
    cache = Cache(1)
    cache.put("key", "value")
    assert cache.get("key") == "value"


def test_overwrite_value():
    cache = Cache(1)
    cache.put("key", "value1")
    cache.put("key", "value2")
    assert cache.get("key") == "value2"


def test_limit_cache_size():
    cache = Cache(5)
    for i in range(6):
        cache.put(f"key{i}", f"value{i}")

    count = 0
    for i in range(6):
        if cache.get(f"key{i}") is not None:
            count += 1
    assert count == 5
