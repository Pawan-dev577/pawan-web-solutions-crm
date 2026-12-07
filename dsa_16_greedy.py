def max_client_meetings(meetings: list[tuple[int, int]]) -> list[tuple[int, int]]:
    # Step 1: End time (x[1]) ke hisab se sort karo
    sorted_meetings = sorted(meetings, key=lambda x: x[1])
    
    selected = []
    last_end_time = -1

    for start, end in sorted_meetings:
        if start >= last_end_time:
            selected.append((start, end))
            last_end_time = end

    return selected


# Interview Test Case: (Start Hour, End Hour)
requests = [(1, 4), (3, 5), (0, 6), (5, 7), (8, 9)]
attended = max_client_meetings(requests)

print(f"Total Meetings Attended: {len(attended)}")
print(f"Selected Schedule      : {attended}")