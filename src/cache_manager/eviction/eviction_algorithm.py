from abc import ABC, abstractmethod


class EvictionAlgorithm(ABC):
    @abstractmethod
    def on_get(self, key):
        pass

    @abstractmethod
    def on_add(self, key):
        pass

    @abstractmethod
    def on_update(self, key):
        pass

    @abstractmethod
    def evict(self):
        pass
