from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        # Is key ko sabse recent (end mein) mark karo
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value

        # Agar capacity se zyada items ho jayein, toh sabse purana (first) hata do
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


# Test Case (Capacity = 2)
lru = LRUCache(2)
lru.put(1, 10)
lru.put(2, 20)
print("get(1):", lru.get(1))       # Output: 10 (1 ab sabse recent hai)
lru.put(3, 30)                     # Capacity full -> 2 evict ho jayega
print("get(2):", lru.get(2))       # Output: -1 (2 hata diya gaya)
print("get(3):", lru.get(3))       # Output: 30
print("get(1):", lru.get(1))       # Output: 10