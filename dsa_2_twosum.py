def find_two_clients(fees: list[int], target: int) -> list[int]:
    # HashMap: {fee: index}
    seen = {}

    for i, fee in enumerate(fees):
        needed = target - fee
        if needed in seen:
            return [seen[needed], i]
        seen[fee] = i

    return []


# Interview Test Cases
client_fees = [2000, 7000, 11000, 15000]
target_revenue = 9000

result = find_two_clients(client_fees, target_revenue)
print(f"Fees List: {client_fees} | Target: ₹{target_revenue}")
print(f"Matching Indices: {result} -> (₹{client_fees[result[0]]} + ₹{client_fees[result[1]]})")