import pytest

from cache_manager import FIFO, LRU, SIEVE, Cache, EvictionAlgorithm


def test_empty_cache():
    assert Cache(2, FIFO).get("a") is None


def test_independent_keys():
    cache = Cache(2, FIFO)
    cache.put("a", 1)
    cache.put("b", 0)
    assert cache.get("a") == 1
    assert cache.get("b") == 0


def test_fifo_read():
    cache = Cache(2, FIFO)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    assert cache.get("a") is None
    assert cache.get("b") == 2
    assert cache.get("c") == 3


def test_fifo_update():
    cache = Cache(2, FIFO)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 4)
    assert cache.get("a") == 4
    assert cache.get("b") == 2
    cache.put("c", 3)
    assert cache.get("a") is None


def test_custom_policy():
    class NewestFirst(EvictionAlgorithm):
        def victim(self, entries):
            return next(reversed(entries))

    cache = Cache(2, NewestFirst)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)
    assert cache.get("a") == 1
    assert cache.get("b") is None


def test_lru_read():
    cache = Cache(2, LRU)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    assert cache.get("b") is None
    assert cache.get("a") == 1


def test_lru_update():
    cache = Cache(2, LRU)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 4)
    cache.put("c", 3)
    assert cache.get("b") is None
    assert cache.get("a") == 4


def test_sieve_read():
    cache = Cache(3, SIEVE)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)
    cache.get("a")
    cache.put("d", 4)
    assert cache.get("b") is None
    cache.put("e", 5)
    assert cache.get("c") is None
    assert cache.get("a") == 1


def test_sieve_full_rotation():
    cache = Cache(2, SIEVE)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("b")
    cache.get("a")
    cache.put("c", 3)
    assert cache.get("a") is None
    assert cache.get("b") == 2


def test_sieve_update():
    cache = Cache(2, SIEVE)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 4)
    cache.put("c", 3)
    assert cache.get("b") is None
    assert cache.get("a") == 4


@pytest.mark.parametrize("capacity", [0, -1])
def test_nonpositive_capacity(capacity):
    with pytest.raises(ValueError):
        Cache(capacity, FIFO)


def test_sieve_wrap_after_last_victim():
    cache = Cache(2, SIEVE)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    cache.put("d", 4)
    assert cache.get("a") is None
    assert cache.get("c") == 3
