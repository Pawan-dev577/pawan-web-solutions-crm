# 1. Climbing Stairs (Bottom-Up DP)
def climb_stairs(n):
    if n <= 2:
        return n
    
    # dp[i] बताएगा कि i-वीं सीढ़ी तक पहुँचने के कितने तरीके हैं
    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2
    
    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
        
    return dp[n]

# 2. House Robber (1D Dynamic Programming)
def rob_houses(nums):
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
        
    # dp[i] बताएगा कि 0 से i तक के घरों से अधिकतम कितनी कमाई हो सकती है
    dp = [0] * len(nums)
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])
    
    for i in range(2, len(nums)):
        loot_current = nums[i] + dp[i - 2]  # आज का घर लूटो + 2 घर पहले तक की कमाई
        skip_current = dp[i - 1]            # आज का घर छोड़ो = पिछले घर तक की कमाई
        dp[i] = max(loot_current, skip_current)
        
    return dp[-1]

# Test Cases
print("Ways to climb 5 stairs:     ", climb_stairs(5))                 # Expected: 8
print("Max loot [2, 7, 9, 3, 1]:   ", rob_houses([2, 7, 9, 3, 1]))     # Expected: 12 (2 + 9 + 1)
print("Max loot [1, 2, 3, 1]:      ", rob_houses([1, 2, 3, 1]))        # Expected: 4  (1 + 3)