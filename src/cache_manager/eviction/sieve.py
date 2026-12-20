from .eviction_algorithm import EvictionAlgorithm


class Sieve(EvictionAlgorithm):
    def __init__(self):
        self._queue = []
        self._visited = {}
        self._hand = 0

    def on_get(self, key):
        self._visited[key] = True

    def on_add(self, key):
        self._queue.append(key)
        self._visited[key] = False

    def on_update(self, key):
        self._visited[key] = True

    def evict(self):
        while self._visited[self._queue[self._hand]]:
            self._visited[self._queue[self._hand]] = False
            self._hand += 1
            self._hand = self._hand % len(self._queue)

        key = self._queue.pop(self._hand)
        del self._visited[key]

        if self._hand >= len(self._queue):
            self._hand = 0

        return key
