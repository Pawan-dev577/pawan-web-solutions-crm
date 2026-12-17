import threading
import time

lock_A = threading.Lock()
lock_B = threading.Lock()

# दोनों Threads को हमेशा एक ही क्रम (Order: पहले lock_A, फिर lock_B) में Lock लेना चाहिए
def task_1():
    with lock_A:
        print("Task 1 acquired Lock A")
        time.sleep(0.1)  # काम का छोटा इंतज़ार
        with lock_B:
            print("Task 1 acquired Lock B -> Work Done!")

def task_2():
    # अगर यहाँ पहले lock_B और फिर lock_A लेते, तो Deadlock हो जाता!
    with lock_A:
        print("Task 2 acquired Lock A")
        time.sleep(0.1)
        with lock_B:
            print("Task 2 acquired Lock B -> Work Done!")

t1 = threading.Thread(target=task_1)
t2 = threading.Thread(target=task_2)

t1.start()
t2.start()

t1.join()
t2.join()

print("Both tasks finished safely without Deadlock!")