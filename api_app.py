import json
import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
DATA_FILE = "clients_data.json"

class ClientSchema(BaseModel):
    name: str
    fee: int
    status: str = "Pending"

def load_clients():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_clients(clients):
    with open(DATA_FILE, "w") as f:
        json.dump(clients, f, indent=4)

@app.get("/")
def home():
    return {"agency": "Pawan Web Solutions", "status": "Real JSON CRM API Live!"}

@app.get("/clients")
def get_clients():
    return load_clients()

@app.post("/clients")
def add_client(client: ClientSchema):
    clients = load_clients()
    new_entry = {
        "name": client.name,
        "fee": client.fee,
        "status": client.status
    }
    clients.append(new_entry)
    save_clients(clients)
    return {"message": f"{client.name} successfully saved!", "client": new_entry}
    # 1. किसी क्लाइंट का स्टेटस अपडेट करने के लिए (PUT)
@app.put("/clients/{client_name}")
def update_status(client_name: str, new_status: str):
    clients = load_clients()
    for c in clients:
        if c["name"].lower() == client_name.lower():
            c["status"] = new_status
            save_clients(clients)
            return {"message": f"{c['name']} ka status '{new_status}' ho gaya!", "client": c}
    return {"error": "Client nahi mila!"}

# 2. किसी क्लाइंट को डिलीट करने के लिए (DELETE)
@app.delete("/clients/{client_name}")
def delete_client(client_name: str):
    clients = load_clients()
    updated_list = [c for c in clients if c["name"].lower() != client_name.lower()]
    if len(updated_list) == len(clients):
        return {"error": "Client nahi mila!"}
    save_clients(updated_list)
    return {"message": f"{client_name} ko CRM se hata diya gaya!"}