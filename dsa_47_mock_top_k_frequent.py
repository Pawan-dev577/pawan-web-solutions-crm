import heapq


def top_k_frequent(nums, k):
    # Step 1: Har number ki frequency gino
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    # Step 2: k size ka Min-Heap banao (count, num) ke hisaab se
    min_heap = []
    for num, count in freq.items():
        heapq.heappush(min_heap, (count, num))
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    # Step 3: Heap mein bache top k numbers nikalo
    return [num for count, num in min_heap]


# Test Cases
print("Test 1 (k=2):", top_k_frequent([1, 1, 1, 2, 2, 3], 2))
print("Test 2 (k=2):", top_k_frequent([4, 4, 4, 6, 6, 7, 7, 7, 7], 2))
print("Test 3 (k=1):", top_k_frequent([9], 1))