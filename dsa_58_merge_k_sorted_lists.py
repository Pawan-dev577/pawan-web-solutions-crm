import heapq

def merge_k_sorted_lists(lists):
    min_heap = []
    
    # Step 1: हर नॉन-खाली लिस्ट का पहला एलिमेंट (value, list_idx, item_idx) हीप में डालो
    for list_idx, lst in enumerate(lists):
        if lst:  # अगर लिस्ट खाली नहीं है
            heapq.heappush(min_heap, (lst[0], list_idx, 0))
            
    result = []
    
    # Step 2: जब तक हीप खाली न हो, सबसे छोटा निकालो और उसी लिस्ट का अगला एलिमेंट डालो
    while min_heap:
        val, list_idx, item_idx = heapq.heappop(min_heap)
        result.append(val)
        
        # चेक करो कि क्या इस लिस्ट में आगे और एलिमेंट बचा है
        if item_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][item_idx + 1]
            heapq.heappush(min_heap, (next_val, list_idx, item_idx + 1))
            
    return result

# Test Cases
lists1 = [
    [1, 4, 5],
    [1, 3, 4],
    [2, 6]
]
print("Merged Lists 1:", merge_k_sorted_lists(lists1))  # Expected: [1, 1, 2, 3, 4, 4, 5, 6]

lists2 = [
    [10, 20, 30],
    [5, 15],
    [],
    [1, 25, 40]
]
print("Merged Lists 2:", merge_k_sorted_lists(lists2))  # Expected: [1, 5, 10, 15, 20, 25, 30, 40]