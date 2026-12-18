from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            print(f"CACHE MISS for '{key}' -> डेटाबेस से लाना पड़ेगा!")
            return -1
        # इस्तेमाल हुआ -> इसे सबसे नया (end में) मार्क कर दो
        self.cache.move_to_end(key)
        print(f"CACHE HIT for '{key}' -> तुरंत मिल गया: {self.cache[key]}")
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        # अगर कैश भर गया -> सबसे पुराने (first) आइटम को हटा दो
        if len(self.cache) > self.capacity:
            removed_key, _ = self.cache.popitem(last=False)
            print(f"EVICTED (Cache Full) -> सबसे पुराना डेटा हटाया: '{removed_key}'")

# Test: सिर्फ़ 2 चीज़ें रखने की क्षमता वाला Cache
cache = LRUCache(capacity=2)

cache.put("client_1", "CarePlus Clinic")
cache.put("client_2", "Pro Fitness Gym")
cache.get("client_1")              # CACHE HIT (अब client_1 सबसे नया है, client_2 सबसे पुराना)
cache.put("client_3", "Smile Dental")  # client_2 हट जाएगा!
cache.get("client_2")              # CACHE MISS (क्योंकि वो हट चुका है)
cache.get("client_3")              # CACHE HIT