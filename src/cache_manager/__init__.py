from abc import ABC, abstractmethod


class EvictionAlgorithm(ABC):
    @abstractmethod
    def victim(self, entries):
        """Return the key to remove from the nonempty cache."""


class FIFO(EvictionAlgorithm):
    def victim(self, entries):
        return next(iter(entries))


class Cache:
    def __init__(self, capacity, algorithm):
        self._values = {}
        self._capacity = capacity
        self._algorithm = algorithm()

    def get(self, key):
        return self._values.get(key)

    def put(self, key, value):
        if key not in self._values and len(self._values) == self._capacity:
            del self._values[self._algorithm.victim(self._values)]
        self._values[key] = value
