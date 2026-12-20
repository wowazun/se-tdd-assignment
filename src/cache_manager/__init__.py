class FIFO:
    pass


class Cache:
    def __init__(self, capacity, algorithm):
        self._values = {}
        self._capacity = capacity

    def get(self, key):
        return self._values.get(key)

    def put(self, key, value):
        if key not in self._values and len(self._values) == self._capacity:
            del self._values[next(iter(self._values))]
        self._values[key] = value
