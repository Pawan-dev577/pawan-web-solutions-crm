import sqlite3

# 1. मेमोरी में एक अस्थायी (in-memory) SQLite डेटाबेस बनाओ
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# 2. दो टेबल बनाओ: clients और projects (Foreign Key के साथ)
cursor.execute("""
CREATE TABLE clients (
    client_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE projects (
    project_id INTEGER PRIMARY KEY,
    client_id INTEGER,
    title TEXT NOT NULL,
    amount INTEGER,
    FOREIGN KEY (client_id) REFERENCES clients(client_id)
)
""")

# 3. डेटा डालो (Insert)
clients_data = [
    (1, "CarePlus Clinic", "Alwar"),
    (2, "Pro Fitness Gym", "Jaipur"),
    (3, "Smile Dental", "Kota")
]
projects_data = [
    (101, 1, "Clinic Website", 15000),
    (102, 1, "Booking CRM", 25000),
    (103, 2, "Gym Landing Page", 12000)
]

cursor.executemany("INSERT INTO clients VALUES (?, ?, ?)", clients_data)
cursor.executemany("INSERT INTO projects VALUES (?, ?, ?, ?)", projects_data)

# 4. Indexing (ताकि client_id से खोजने की स्पीड बहुत तेज़ हो जाए)
cursor.execute("CREATE INDEX idx_projects_client_id ON projects(client_id)")

# 5. INNER JOIN — सिर्फ़ वो क्लाइंट्स जिनका कोई प्रोजेक्ट है
print("--- INNER JOIN (Clients with Projects) ---")
cursor.execute("""
SELECT c.name, p.title, p.amount
FROM clients c
INNER JOIN projects p ON c.client_id = p.client_id
""")
for row in cursor.fetchall():
    print(row)

# 6. LEFT JOIN — सारे क्लाइंट्स (भले ही अभी कोई प्रोजेक्ट न हो)
print("\n--- LEFT JOIN (All Clients) ---")
cursor.execute("""
SELECT c.name, p.title, p.amount
FROM clients c
LEFT JOIN projects p ON c.client_id = p.client_id
""")
for row in cursor.fetchall():
    print(row)

# 7. GROUP BY + Aggregation — हर क्लाइंट का कुल बिल
print("\n--- GROUP BY (Total Revenue per Client) ---")
cursor.execute("""
SELECT c.name, SUM(p.amount) AS total_revenue
FROM clients c
INNER JOIN projects p ON c.client_id = p.client_id
GROUP BY c.name
HAVING total_revenue > 15000
ORDER BY total_revenue DESC
""")
for row in cursor.fetchall():
    print(row)

conn.close()