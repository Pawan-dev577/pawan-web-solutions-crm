import heapq

class MedianFinder:
    def __init__(self):
        self.small = []  # Max-Heap (निगेटिव वैल्यू रखेंगे) -> छोटे आधे नंबरों के लिए
        self.large = []  # Min-Heap (पॉजिटिव वैल्यू रखेंगे) -> बड़े आधे नंबरों के लिए

    def add_num(self, num):
        # Step 1: पहले 'small' (Max-Heap) में डालो और उसका सबसे बड़ा निकालकर 'large' को दो
        heapq.heappush(self.small, -num)
        largest_in_small = -heapq.heappop(self.small)
        heapq.heappush(self.large, largest_in_small)

        # Step 2: बैलेंस रखो — 'small' में हमेशा 'large' के बराबर या 1 ज़्यादा एलिमेंट हो
        if len(self.large) > len(self.small):
            smallest_in_large = heapq.heappop(self.large)
            heapq.heappush(self.small, -smallest_in_large)

    def find_median(self):
        # अगर विषम (Odd) संख्या में नंबर हैं, तो 'small' का टॉप ही बीच वाला नंबर है
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        
        # अगर सम (Even) संख्या में नंबर हैं, तो दोनों के टॉप का औसत निकालो
        return (-self.small[0] + self.large[0]) / 2.0

# Test Case: Live Stream of Numbers
mf = MedianFinder()
stream = [10, 20, 30, 40, 5]

for val in stream:
    mf.add_num(val)
    print(f"Added {val} -> Current Median: {mf.find_median()}")