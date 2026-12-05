import sqlite3

# 1. Asli Database file se connect karna (khud ban jayegi)
conn = sqlite3.connect("pawan_crm.db")
cursor = conn.cursor()

# 2. SQL Table banana (agar pehle se nahi bani hai)
cursor.execute("""
CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    fee INTEGER NOT NULL,
    status TEXT DEFAULT 'Pending'
)
""")

# 3. Database mein naya data dalna (INSERT)
cursor.execute("DELETE FROM clients")  # Purana test data saaf karne ke liye
cursor.execute("INSERT INTO clients (name, fee, status) VALUES (?, ?, ?)", ("CarePlus Clinic", 5000, "Paid"))
cursor.execute("INSERT INTO clients (name, fee, status) VALUES (?, ?, ?)", ("Royal Fitness", 8000, "Pending"))
cursor.execute("INSERT INTO clients (name, fee, status) VALUES (?, ?, ?)", ("City Hospital", 25000, "Paid"))
conn.commit()

# 4. SQL Query se sirf 'Paid' clients aur unka Total Revenue nikalna
print("--- PAID CLIENTS (SQL SE) ---")
cursor.execute("SELECT id, name, fee FROM clients WHERE status = 'Paid'")
for row in cursor.fetchall():
    print(f"ID: {row[0]} | {row[1]} -> ₹{row[2]}")

cursor.execute("SELECT SUM(fee) FROM clients WHERE status = 'Paid'")
total_paid = cursor.fetchone()[0]
print("\nTotal Paid Revenue: ₹", total_paid)

conn.close()