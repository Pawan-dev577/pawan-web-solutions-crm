import time
import sqlite3

# RAM mein Cache (HashMap)
cache = {}

def get_clients_report():
    # 1. Pehle RAM (Cache) mein check karo
    if "report" in cache:
        print("⚡ [CACHE HIT] Seedha RAM se data mila (0.0001s)!")
        return cache["report"]

    # 2. Agar Cache mein nahi hai (Cache Miss), tab Database se lao
    print("🐢 [CACHE MISS] Database (Disk) se data padha ja raha hai...")
    time.sleep(1.5)  # Maan lo heavy SQL query mein 1.5 second lagte hain

    conn = sqlite3.connect("pawan_crm.db")
    cursor = conn.cursor()
    cursor.execute("SELECT name, city FROM clients")
    data = cursor.fetchall()
    conn.close()

    # Agli baar ke liye RAM (Cache) mein save kar lo
    cache["report"] = data
    return data

# Pehli baar call (Database se aayega - slow)
start = time.time()
print("Result 1:", get_clients_report())
print("Time taken:", round(time.time() - start, 3), "sec\n")

# Doosri baar call (Seedha Cache se aayega - super fast)
start = time.time()
print("Result 2:", get_clients_report())
print("Time taken:", round(time.time() - start, 3), "sec")