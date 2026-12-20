import pytest

from cache_manager.cache import Cache
from cache_manager.eviction.fifo import Fifo
from cache_manager.eviction.lru import Lru


@pytest.mark.parametrize("eviction_algorithm_class", [Fifo, Lru])
def test_get_nonexistent_key(eviction_algorithm_class):
    cache = Cache(1, eviction_algorithm_class())
    assert cache.get("key") is None


@pytest.mark.parametrize("eviction_algorithm_class", [Fifo, Lru])
def test_put_and_get_value(eviction_algorithm_class):
    cache = Cache(1, eviction_algorithm_class())
    cache.put("key", "value")
    assert cache.get("key") == "value"


@pytest.mark.parametrize("eviction_algorithm_class", [Fifo, Lru])
def test_overwrite_value(eviction_algorithm_class):
    cache = Cache(1, eviction_algorithm_class())
    cache.put("key", "value1")
    cache.put("key", "value2")
    assert cache.get("key") == "value2"


@pytest.mark.parametrize("eviction_algorithm_class", [Fifo, Lru])
def test_limit_cache_size(eviction_algorithm_class):
    cache = Cache(5, eviction_algorithm_class())
    for i in range(6):
        cache.put(f"key{i}", f"value{i}")

    count = 0
    for i in range(6):
        if cache.get(f"key{i}") is not None:
            count += 1
    assert count == 5
