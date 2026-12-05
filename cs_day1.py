fees = [5000, 8000, 6000, 3000]
target = 11000

# O(1) HashMap (Dictionary) ka use karke 1 baar me jawab nikalna
seen = {}  # {fee: index}

for i, fee in enumerate(fees):
    needed = target - fee
    if needed in seen:
        print(f"Mil gaya! Client {seen[needed]} (₹{needed}) + Client {i} (₹{fee}) = ₹{target}")
    seen[fee] = i