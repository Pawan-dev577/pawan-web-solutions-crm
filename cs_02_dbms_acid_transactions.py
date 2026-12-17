import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# 1. Accounts टेबल बनाओ (CHECK शर्त के साथ ताकि बैलेंस कभी नेगेटिव न हो)
cursor.execute("""
CREATE TABLE accounts (
    account_id INTEGER PRIMARY KEY,
    owner TEXT NOT NULL,
    balance INTEGER NOT NULL CHECK(balance >= 0)
)
""")

cursor.execute("INSERT INTO accounts VALUES (1, 'Pawan', 5000)")
cursor.execute("INSERT INTO accounts VALUES (2, 'Amit', 2000)")
conn.commit()

def transfer_money(sender_id, receiver_id, amount):
    try:
        print(f"\nTrying to transfer Rs {amount}...")
        # Transaction शुरू: अगर दोनों क्वेरी सही हुईं तभी COMMIT होगा
        cursor.execute("UPDATE accounts SET balance = balance - ? WHERE account_id = ?", (amount, sender_id))
        cursor.execute("UPDATE accounts SET balance = balance + ? WHERE account_id = ?", (amount, receiver_id))
        
        conn.commit()  # सब कुछ सही रहा -> स्थायी रूप से सेव कर दो (Durability)
        print("Transfer SUCCESS! (Committed)")
    except sqlite3.IntegrityError as e:
        # अगर बीच में कोई नियम टूटा (जैसे balance < 0) -> सब रद्द कर दो (Atomicity)
        conn.rollback()
        print("Transfer FAILED! Rolled back all changes. Reason:", e)

def show_balances():
    cursor.execute("SELECT owner, balance FROM accounts")
    print("Current Balances:", cursor.fetchall())

show_balances()

# Case 1: सही ट्रांज़ैक्शन (Pawan के पास 5000 हैं, 2000 भेजना मुमकिन है)
transfer_money(1, 2, 2000)
show_balances()

# Case 2: फेल होने वाला ट्रांज़ैक्शन (Pawan के पास अब 3000 हैं, 10000 भेजना नामुमकिन है)
transfer_money(1, 2, 10000)
show_balances()  # बैलेंस बिल्कुल वैसा ही (3000 और 4000) रहेगा!

conn.close()