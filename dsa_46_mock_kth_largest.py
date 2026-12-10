import heapq


def find_kth_largest(nums, k):
    min_heap = []

    for num in nums:
        heapq.heappush(min_heap, num)
        # Agar heap mein k se zyada elements ho jayein, toh sabse chhota hata do
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    # Top k bade numbers mein sabse chhota hi Kth Largest hoga
    return min_heap[0]


# Test Cases
print("Test 1 (k=2):", find_kth_largest([3, 2, 1, 5, 6, 4], 2))
print("Test 2 (k=4):", find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
print("Test 3 (k=1):", find_kth_largest([10, 50, 20, 40], 1))