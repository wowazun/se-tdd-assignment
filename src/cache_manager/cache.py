class Cache:
    def __init__(self, capacity):
        self._cache = {}
        self._capacity = capacity

    def get(self, key):
        return self._cache.get(key, None)

    def put(self, key, value):
        if key not in self._cache and len(self._cache) >= self._capacity:
            return

        self._cache[key] = value
