from cache_manager.eviction.eviction_algorithm import EvictionAlgorithm


class Cache:
    def __init__(self, capacity, eviction_algorithm: EvictionAlgorithm):
        self._data = {}
        self._capacity = capacity
        self._eviction_algorithm = eviction_algorithm

    def get(self, key):
        if key not in self._data:
            return None

        self._eviction_algorithm.on_get(key)

        return self._data.get(key, None)

    def put(self, key, value):
        if key in self._data:
            self._eviction_algorithm.on_update(key)
        else:
            self._eviction_algorithm.on_add(key)

        if key not in self._data and len(self._data) >= self._capacity:
            eviction_key = self._eviction_algorithm.evict()
            del self._data[eviction_key]

        self._data[key] = value
