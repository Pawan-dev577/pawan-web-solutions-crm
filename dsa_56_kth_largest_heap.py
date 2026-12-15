import heapq

def find_kth_largest(nums, k):
    min_heap = []  # Sirf top 'k' bade numbers rakhne ke liye box
    
    for num in nums:
        # 1. Naya number box mein daalo
        heapq.heappush(min_heap, num)
        
        # 2. Agar box mein k se zyada elements ho gaye, toh sabse chhota bahar nikalo
        if len(min_heap) > k:
            heapq.heappop(min_heap)
            
    # Box ke sabse upar (index 0) par hi K-th largest number baitha hoga
    return min_heap[0]

# Test Cases
nums1 = [3, 2, 1, 5, 6, 4]
print("2nd Largest in [3,2,1,5,6,4]:", find_kth_largest(nums1, 2))  # Expected: 5

nums2 = [3, 2, 3, 1, 2, 4, 5, 5, 6]
print("4th Largest in nums2:        ", find_kth_largest(nums2, 4))  # Expected: 4
# 2. K-th Smallest using Max-Heap trick (-num)
def find_kth_smallest(nums, k):
    max_heap = []
    
    for num in nums:
        heapq.heappush(max_heap, -num)  # निगेटिव करके डालो
        if len(max_heap) > k:
            heapq.heappop(max_heap)     # सबसे बड़ा नंबर बाहर निकलेगा
            
    return -max_heap[0]                 # वापस पॉजिटिव करके लौटाओ

print("2nd Smallest in [3,2,1,5,6,4]:", find_kth_smallest(nums1, 2))  # Expected: 2