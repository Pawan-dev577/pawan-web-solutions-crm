from collections import OrderedDict


class ClientLRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, client_id: str) -> str:
        if client_id not in self.cache:
            return "Not Found"
        # Istemaal hone par ise sabse naya (Most Recent) bana do
        self.cache.move_to_end(client_id)
        return self.cache[client_id]

    def put(self, client_id: str, client_name: str):
        if client_id in self.cache:
            self.cache.move_to_end(client_id)
        self.cache[client_id] = client_name

        # Agar capacity se zyada ho jaye, toh sabse purana (Least Recent) hata do
        if len(self.cache) > self.capacity:
            removed = self.cache.popitem(last=False)
            print(f"Cache Full! Removed oldest: {removed}")


# Interview Test Case (Capacity = 2)
lru = ClientLRUCache(2)
lru.put("C1", "Apex Clinic")
lru.put("C2", "Pro Fitness")
print("Get C1:", lru.get("C1"))       # Apex Clinic (C1 ab sabse naya ban gaya)
lru.put("C3", "Spice Kitchen")       # C2 sabse purana tha, isliye remove hoga
print("Get C2:", lru.get("C2"))       # Not Found
print("Get C3:", lru.get("C3"))       # Spice Kitchen