from cache_manager.cache import Cache
from cache_manager.eviction.fifo import Fifo


def test_replace_oldest_when_over_capacity():
    fifo = Fifo()
    cache = Cache(3, fifo)
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.put("key4", "value4")
    assert cache.get("key1") is None
    assert cache.get("key2") == "value2"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"


def test_replace_oldest_repeatedly_when_over_capacity():
    fifo = Fifo()
    cache = Cache(3, fifo)

    for i in range(10):
        cache.put(f"key{i}", f"value{i}")

    for i in range(7):
        assert cache.get(f"key{i}") is None

    for i in range(7, 10):
        assert cache.get(f"key{i}") == f"value{i}"


def test_overwrite_not_change_eviction_order():
    fifo = Fifo()
    cache = Cache(3, fifo)
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.put("key2", "new_value2")
    cache.put("key4", "value4")
    assert cache.get("key1") is None
    assert cache.get("key2") == "new_value2"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"


def test_not_change_eviction_order_when_getting():
    fifo = Fifo()
    cache = Cache(3, fifo)
    cache.put("key1", "value1")
    cache.put("key2", "value2")
    cache.put("key3", "value3")
    cache.get("key1")
    cache.put("key4", "value4")
    assert cache.get("key1") is None
    assert cache.get("key2") == "value2"
    assert cache.get("key3") == "value3"
    assert cache.get("key4") == "value4"
