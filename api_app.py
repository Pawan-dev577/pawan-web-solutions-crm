import sqlite3
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_NAME = "pawan_crm.db"
cache = {}

class ClientSchema(BaseModel):
    name: str
    fee: int
    status: str = "Pending"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS crm_clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            fee INTEGER NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.get("/")
async def home():
    return FileResponse("index.html")

@app.get("/clients")
async def get_clients():
    if "all_clients" in cache:
        print("⚡ [CACHE HIT] RAM se clients bheje gaye!")
        return cache["all_clients"]

    print("🐢 [CACHE MISS] SQLite Database se data nikala gaya...")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT name, fee, status FROM crm_clients")
    rows = cursor.fetchall()
    conn.close()

    clients_list = [{"name": r[0], "fee": r[1], "status": r[2]} for r in rows]
    cache["all_clients"] = clients_list
    return clients_list

@app.post("/clients")
async def add_client(client: ClientSchema):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO crm_clients (name, fee, status) VALUES (?, ?, ?)",
        (client.name, client.fee, client.status)
    )
    conn.commit()
    conn.close()
    cache.clear()
    return {"message": f"{client.name} saved in SQLite!"}

@app.put("/clients/{name}")
async def mark_paid(name: str, new_status: str = "Paid"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE crm_clients SET status = ? WHERE name = ?", (new_status, name))
    conn.commit()
    conn.close()
    cache.clear()
    return {"message": f"{name} updated to {new_status}!"}

@app.delete("/clients/{name}")
async def delete_client(name: str):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM crm_clients WHERE name = ?", (name,))
    conn.commit()
    conn.close()
    cache.clear()
    return {"message": f"{name} deleted from SQLite!"}