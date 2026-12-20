from abc import ABC, abstractmethod
from collections import OrderedDict


class EvictionAlgorithm(ABC):
    def access(self, entries, key):
        """Record a hit if required by this policy."""

    @abstractmethod
    def victim(self, entries):
        """Return the key to remove from the nonempty cache."""


class FIFO(EvictionAlgorithm):
    def victim(self, entries):
        return next(iter(entries))


class LRU(EvictionAlgorithm):
    def access(self, entries, key):
        entries.move_to_end(key)

    def victim(self, entries):
        return next(iter(entries))


class Cache:
    def __init__(self, capacity: int, algorithm: type[EvictionAlgorithm]):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._values = OrderedDict()
        self._capacity = capacity
        self._algorithm = algorithm()

    def get(self, key):
        if key in self._values:
            self._algorithm.access(self._values, key)
        return self._values.get(key)

    def put(self, key, value):
        if key in self._values:
            self._algorithm.access(self._values, key)
        elif len(self._values) == self._capacity:
            del self._values[self._algorithm.victim(self._values)]
        self._values[key] = value


class SIEVE(EvictionAlgorithm):
    def __init__(self):
        self._visited = set()
        self._hand = 0

    def access(self, entries, key):
        self._visited.add(key)

    def victim(self, entries):
        keys = list(entries)
        while keys[self._hand] in self._visited:
            self._visited.remove(keys[self._hand])
            self._hand = (self._hand + 1) % len(keys)
        # Deletion shifts the next candidate into the same position.
        victim = keys[self._hand]
        if self._hand == len(keys) - 1:
            self._hand = 0
        return victim
