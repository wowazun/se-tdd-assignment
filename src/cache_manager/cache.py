class Cache:
    def __init__(self):
        self._cache = {}

    def get(self, key):
        return self._cache.get(key, None)
