def merge_sorted_fees(list1: list[int], list2: list[int]) -> list[int]:
    i, j = 0, 0
    merged = []

    # Jab tak dono lists mein elements bache hain
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    # Bache hue elements ko seedha jod do
    merged.extend(list1[i:])
    merged.extend(list2[j:])
    return merged


# Interview Test Case
branch_alwar = [2000, 5000, 9000]
branch_jaipur = [3000, 6000, 12000]

final_list = merge_sorted_fees(branch_alwar, branch_jaipur)
print(f"Alwar Branch : {branch_alwar}")
print(f"Jaipur Branch: {branch_jaipur}")
print(f"Merged Sorted: {final_list}")