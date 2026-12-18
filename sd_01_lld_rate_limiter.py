import time
from collections import deque

class RateLimiter:
    def __init__(self, max_requests, window_seconds):
        self.max_requests = max_requests      # तय समय में अधिकतम कितनी रिक्वेस्ट
        self.window_seconds = window_seconds  # समय की सीमा (सेकंड में)
        self.user_requests = {}               # user_id -> timestamps की Queue (deque)

    def allow_request(self, user_id):
        now = time.time()

        # अगर यूज़र पहली बार आया है, तो उसके लिए खाली Queue बनाओ
        if user_id not in self.user_requests:
            self.user_requests[user_id] = deque()

        timestamps = self.user_requests[user_id]

        # Step 1: जो रिक्वेस्ट समय-सीमा (window) से पुरानी हो चुकी हैं, उन्हें हटा दो
        while timestamps and (now - timestamps[0]) > self.window_seconds:
            timestamps.popleft()

        # Step 2: चेक करो कि क्या लिमिट बची है?
        if len(timestamps) < self.max_requests:
            timestamps.append(now)
            return True  # Allow (200 OK)
        else:
            return False  # Block (429 Too Many Requests)

# Test: हर 3 सेकंड में अधिकतम 3 रिक्वेस्ट allowed
limiter = RateLimiter(max_requests=3, window_seconds=3)

print("--- User 'pawan' sends 5 requests quickly ---")
for i in range(1, 6):
    allowed = limiter.allow_request("pawan")
    status = "ALLOWED (200 OK)" if allowed else "BLOCKED (429 Too Many Requests)"
    print(f"Request {i}: {status}")

print("\nWaiting 3.1 seconds for window to reset...")
time.sleep(3.1)

print("Request 6 after waiting:", "ALLOWED (200 OK)" if limiter.allow_request("pawan") else "BLOCKED")