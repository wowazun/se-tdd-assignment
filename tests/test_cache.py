import pytest

from cache_manager.cache import Cache


@pytest.mark.parametrize("eviction_algorithm", ["FIFO", "LRU"])
def test_get_nonexistent_key(eviction_algorithm):
    cache = Cache(1, eviction_algorithm)
    assert cache.get("key") is None


@pytest.mark.parametrize("eviction_algorithm", ["FIFO", "LRU"])
def test_put_and_get_value(eviction_algorithm):
    cache = Cache(1, eviction_algorithm)
    cache.put("key", "value")
    assert cache.get("key") == "value"


@pytest.mark.parametrize("eviction_algorithm", ["FIFO", "LRU"])
def test_overwrite_value(eviction_algorithm):
    cache = Cache(1, eviction_algorithm)
    cache.put("key", "value1")
    cache.put("key", "value2")
    assert cache.get("key") == "value2"


@pytest.mark.parametrize("eviction_algorithm", ["FIFO", "LRU"])
def test_limit_cache_size(eviction_algorithm):
    cache = Cache(5, eviction_algorithm)
    for i in range(6):
        cache.put(f"key{i}", f"value{i}")

    count = 0
    for i in range(6):
        if cache.get(f"key{i}") is not None:
            count += 1
    assert count == 5
