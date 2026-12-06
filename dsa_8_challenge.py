def find_first_duplicate(ids):
    seen = set()

    for cid in ids:
        if cid in seen:
            return cid

        seen.add(cid)

    return None


client_ids = [101, 205, 309, 205, 412, 101]

result = find_first_duplicate(client_ids)

print("First Duplicate ID:", result)