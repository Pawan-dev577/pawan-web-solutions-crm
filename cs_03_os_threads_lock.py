import threading

counter = 0
lock = threading.Lock()

# 1. बिना Lock के (Race Condition का ख़तरा)
def increment_without_lock(n):
    global counter
    for _ in range(n):
        counter += 1

# 2. Lock (Mutex) के साथ (पूरी तरह सुरक्षित)
def increment_with_lock(n):
    global counter
    for _ in range(n):
        with lock:  # एक बार में सिर्फ़ एक Thread अंदर जाएगा
            counter += 1

# --- Test 1: Safe with Lock ---
counter = 0
t1 = threading.Thread(target=increment_with_lock, args=(100000,))
t2 = threading.Thread(target=increment_with_lock, args=(100000,))

t1.start()
t2.start()
t1.join()
t2.join()

print("With Lock (Expected 200000):   ", counter)

# --- Test 2: Without Lock ---
counter = 0
t3 = threading.Thread(target=increment_without_lock, args=(100000,))
t4 = threading.Thread(target=increment_without_lock, args=(100000,))

t3.start()
t4.start()
t3.join()
t4.join()

print("Without Lock (Expected 200000):", counter)