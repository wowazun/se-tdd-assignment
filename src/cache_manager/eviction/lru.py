from collections import OrderedDict

from .eviction_algorithm import EvictionAlgorithm


class Lru(EvictionAlgorithm):
    def __init__(self):
        self._dict = OrderedDict()

    def on_get(self, key):
        self._dict.move_to_end(key)

    def on_add(self, key):
        self._dict[key] = None

    def on_update(self, key):
        self._dict.move_to_end(key)

    def evict(self):
        key, _ = self._dict.popitem(last=False)
        return key
