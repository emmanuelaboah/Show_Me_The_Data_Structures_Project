"""Least recently used cache for the Udacity data structures exercise."""

from collections import OrderedDict


class LRU_Cache:
    def __init__(self, capacity):
        if type(capacity) is not int or capacity < 0:
            raise ValueError("Capacity must be a nonnegative integer")
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        value = self.cache.pop(key)
        self.cache[key] = value
        return value

    def set(self, key, value):
        if not self.capacity:
            return
        if key in self.cache:
            self.cache.pop(key)
        elif len(self.cache) == self.capacity:
            self.cache.popitem(last=False)
        self.cache[key] = value


if __name__ == "__main__":
    cache = LRU_Cache(2)
    cache.set("a", 1)
    cache.set("b", 2)
    assert cache.get("a") == 1
    cache.set("c", 3)
    assert cache.get("b") == -1
    cache.set("a", 4)
    cache.set("d", 0)
    assert cache.get("c") == -1
    assert cache.get("a") == 4 and cache.get("d") == 0
    disabled = LRU_Cache(0)
    disabled.set(1, 1)
    assert disabled.get(1) == -1
