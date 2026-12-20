class FIFO:
    pass


class Cache:
    def __init__(self, capacity, algorithm):
        self._values = {}

    def get(self, key):
        return self._values.get(key)

    def put(self, key, value):
        self._values[key] = value
