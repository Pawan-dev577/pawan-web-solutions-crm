def merge_overlapping_slots(intervals: list[list[int]]) -> list[list[int]]:
    if not intervals:
        return []

    # Step 1: Start time ke hisab se sort karo
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    for current in intervals[1:]:
        last_merged = merged[-1]
        # Agar current slot ka start, pichhle slot ke end se chhota ya barabar hai
        if current[0] <= last_merged[1]:
            last_merged[1] = max(last_merged[1], current[1])
        else:
            merged.append(current)

    return merged


# Interview Test Case
raw_slots = [[8, 10], [1, 3], [15, 18], [2, 6]]
clean_slots = merge_overlapping_slots(raw_slots)

print(f"Raw Slots   : {raw_slots}")
print(f"Merged Slots: {clean_slots}")