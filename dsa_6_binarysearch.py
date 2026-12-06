def find_insert_position(fees: list[int], target: int) -> int:
    left, right = 0, len(fees) - 1

    while left <= right:
        mid = (left + right) // 2
        if fees[mid] == target:
            return mid
        elif fees[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return left


# Interview Test Cases
sorted_fees = [2000, 5000, 8000, 12000, 18000]

print(f"Sorted Fees: {sorted_fees}")
print(f"₹12000 kahan hai?      -> Index {find_insert_position(sorted_fees, 12000)}")
print(f"₹10000 kahan fit hoga? -> Index {find_insert_position(sorted_fees, 10000)}")
print(f"₹1000 kahan fit hoga?  -> Index {find_insert_position(sorted_fees, 1000)}")