from collections import deque

from .eviction_algorithm import EvictionAlgorithm


class Fifo(EvictionAlgorithm):
    def __init__(self):
        self._queue = deque()

    def on_get(self, key):
        pass

    def on_add(self, key):
        self._queue.append(key)

    def on_update(self, key):
        pass

    def evict(self):
        return self._queue.popleft()
