class Cache:
    def __init__(self, capacity):
        self._data = {}
        self._capacity = capacity

    def get(self, key):
        return self._data.get(key, None)

    def put(self, key, value):
        if key not in self._data and len(self._data) >= self._capacity:
            del self._data[next(iter(self._data))]

        self._data[key] = value
