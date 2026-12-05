# Sorted list (chhote se bade kram mein)
fees = [2000, 3500, 5000, 6000, 8000, 12000, 15000, 20000]
target = 12000

low = 0
high = len(fees) - 1
steps = 0

while low <= high:
    steps += 1
    mid = (low + high) // 2  # Beech ka index nikala
    print(f"Step {steps}: Beech mein check kiya ₹{fees[mid]}")

    if fees[mid] == target:
        print(f"Mil gaya! ₹{target} index {mid} par hai (sirf {steps} steps mein)")
        break
    elif fees[mid] < target:
        low = mid + 1   # Baaya (chhota) hissa chhod do
    else:
        high = mid - 1  # Daaya (bada) hissa chhod do