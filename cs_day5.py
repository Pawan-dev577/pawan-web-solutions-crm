clients = [
    {"name": "CarePlus Clinic", "fee": 5000},
    {"name": "Royal Fitness", "fee": 8000},
    {"name": "Alwar Dental", "fee": 6000},
    {"name": "City Hospital", "fee": 15000}
]

# 1. Manual Bubble Sort (Samajhne ke liye ki andar kya hota hai - O(n^2))
def bubble_sort_clients(data):
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j]["fee"] < arr[j + 1]["fee"]:  # Badi fee ko aage lao
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

print("--- Top Clients (Highest Fee First) ---")
for c in bubble_sort_clients(clients):
    print(f"{c['name']}: ₹{c['fee']}")

# 2. Real-World Fast Sort (Python Timsort - O(n log n))
fast_sorted = sorted(clients, key=lambda x: x["fee"], reverse=True)
print("\nFast Sort Top Client:", fast_sorted[0]["name"], "-> ₹", fast_sorted[0]["fee"])