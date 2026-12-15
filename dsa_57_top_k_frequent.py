import heapq

def top_k_frequent(nums, k):
    # Step 1: हर नंबर कितनी बार आया है, उसकी गिनती (Frequency Map) बनाओ
    count = {}
    for num in nums:
        count[num] = count.get(num, 0) + 1
        
    # Step 2: Min-Heap में (frequency, num) डालो और साइज़ k तक सीमित रखो
    min_heap = []
    for num, freq in count.items():
        heapq.heappush(min_heap, (freq, num))
        
        # अगर k से ज़्यादा आइटम हो गए, तो सबसे कम फ़्रीक्वेंसी वाला बाहर निकाल दो
        if len(min_heap) > k:
            heapq.heappop(min_heap)
            
    # Step 3: हीप में बचे हुए टॉप k नंबर निकाल लो
    result = [num for freq, num in min_heap]
    return result

# Test Cases
print("Top 2 in [1,1,1,2,2,3]:", top_k_frequent([1, 1, 1, 2, 2, 3], 2))  # Expected: [2, 1] या [1, 2]
print("Top 1 in [7,7,8,9,7,8]:", top_k_frequent([7, 7, 8, 9, 7, 8], 1))  # Expected: [7]