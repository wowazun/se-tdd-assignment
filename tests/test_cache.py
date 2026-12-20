from cache_manager import FIFO, Cache


def test_empty_cache():
    assert Cache(2, FIFO).get("a") is None
