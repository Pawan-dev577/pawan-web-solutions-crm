def merge_intervals(intervals):
    if not intervals:
        return []

    # Step 1: शुरुआती समय (start) के हिसाब से sort करो
    intervals.sort(key=lambda x: x[0])

    # Step 2: पहले interval से merged लिस्ट शुरू करो
    merged = [intervals[0]]

    # Step 3: बाकी intervals को चेक करके overlap होने पर जोड़ो
    for start, end in intervals[1:]:
        last_end = merged[-1][1]

        if start <= last_end:
            # Overlap है -> दोनों में से बड़ा end समय चुन लो
            merged[-1][1] = max(last_end, end)
        else:
            # Overlap नहीं है -> नया interval सीधे जोड़ दो
            merged.append([start, end])

    return merged

# Test Cases
print("Merged 1:", merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))  # Expected: [[1, 6], [8, 10], [15, 18]]
print("Merged 2:", merge_intervals([[1, 4], [4, 5]]))                      # Expected: [[1, 5]]
print("Merged 3:", merge_intervals([[1, 4], [2, 3]]))                      # Expected: [[1, 4]]