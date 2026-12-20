class Cache:
    def __init__(self, capacity, eviction_algorithm):
        self._data = {}
        self._capacity = capacity
        self._eviction_algorithm = eviction_algorithm

    def get(self, key):
        if key not in self._data:
            return None

        if self._eviction_algorithm == "LRU":
            self._data[key] = self._data.pop(key)

        return self._data.get(key, None)

    def put(self, key, value):
        if self._eviction_algorithm == "LRU":
            if key in self._data:
                self._data.pop(key)

        if key not in self._data and len(self._data) >= self._capacity:
            del self._data[next(iter(self._data))]

        self._data[key] = value
