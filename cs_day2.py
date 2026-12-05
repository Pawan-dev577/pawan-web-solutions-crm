from collections import deque

# 1. STACK (LIFO) - Browser Back Button
history = []
history.append("google.com")
history.append("pawan-web-solutions.com")
history.append("pawan-web-solutions.com/pricing")

print("Abhi ka page:", history[-1])
history.pop()  # Back button dabaya (aakhiri page hata)
print("Back dabane ke baad:", history[-1])

print("-" * 35)

# 2. QUEUE (FIFO) - Server par aane wali Client Requests
server_queue = deque()
server_queue.append("Request 1: CarePlus Clinic")
server_queue.append("Request 2: Royal Fitness")
server_queue.append("Request 3: Alwar Dental")

while server_queue:
    current = server_queue.popleft()  # Jo pehle aaya, wo pehle process hoga
    print("Processing ->", current)