from cache_manager.cache import Cache


def test_get_nonexistent_key():
    cache = Cache()
    assert cache.get("key") is None
