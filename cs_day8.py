import sqlite3

conn = sqlite3.connect("pawan_crm.db")
cursor = conn.cursor()

# Purani tables saaf karke 2 nayi Relational Tables banate hain
cursor.execute("DROP TABLE IF EXISTS projects")
cursor.execute("DROP TABLE IF EXISTS clients")

# Table 1: Clients (Sirf Client ki detail)
cursor.execute("""
CREATE TABLE clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    city TEXT NOT NULL
)
""")

# Table 2: Projects (Client ID se juda hua kaam)
cursor.execute("""
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id INTEGER,
    service TEXT NOT NULL,
    fee INTEGER NOT NULL,
    FOREIGN KEY (client_id) REFERENCES clients(id)
)
""")

# Clients dalte hain
cursor.execute("INSERT INTO clients (name, city) VALUES ('CarePlus Clinic', 'Alwar')")
cursor.execute("INSERT INTO clients (name, city) VALUES ('City Hospital', 'Jaipur')")

# Projects dalte hain (CarePlus Clinic ke 2 projects hain)
cursor.execute("INSERT INTO projects (client_id, service, fee) VALUES (1, 'Clinic Website', 5000)")
cursor.execute("INSERT INTO projects (client_id, service, fee) VALUES (1, 'Google Maps SEO', 3000)")
cursor.execute("INSERT INTO projects (client_id, service, fee) VALUES (2, 'Hospital Portal', 25000)")
conn.commit()

# SQL INNER JOIN: Dono tables ko jodkar report nikalna
print("--- CLIENT-WISE PROJECT REPORT (SQL JOIN) ---")
cursor.execute("""
SELECT clients.name, clients.city, projects.service, projects.fee
FROM projects
INNER JOIN clients ON projects.client_id = clients.id
""")

for row in cursor.fetchall():
    print(f"{row[0]} ({row[1]}) -> {row[2]} : ₹{row[3]}")

conn.close()