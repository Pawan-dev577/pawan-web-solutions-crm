import json
import os


class Client:
    def __init__(self, name, business_type, price, status="Pending"):
        self.name = name
        self.business_type = business_type
        self.price = price
        self.status = status

    def mark_paid(self):
        self.status = "Paid"

    # Object ko dictionary mein badalna (JSON file mein save karne ke liye)
    def to_dict(self):
        return {
            "name": self.name,
            "business_type": self.business_type,
            "price": self.price,
            "status": self.status
        }

    def show_info(self, index):
        print(f"{index}. {self.name} ({self.business_type}) | ₹{self.price} | [{self.status}]")


class Agency:
    def __init__(self, agency_name, filename="clients_data.json"):
        self.agency_name = agency_name
        self.filename = filename
        self.clients = []
        self.load_data()  # App khulte hi purana data load karega

    def save_data(self):
        data = [c.to_dict() for c in self.clients]
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                for item in data:
                    client = Client(
                        item["name"],
                        item["business_type"],
                        item["price"],
                        item["status"]
                    )
                    self.clients.append(client)

    def add_client(self, name, business_type, price):
        new_client = Client(name, business_type, price)
        self.clients.append(new_client)
        self.save_data()
        print(f"✅ '{name}' successfully save ho gaya!")

    def show_clients(self):
        print(f"\n=== {self.agency_name} — Clients ({len(self.clients)}) ===")
        if not self.clients:
            print("Abhi koi client nahi hai.")
            return
        for i, c in enumerate(self.clients, start=1):
            c.show_info(i)

    def mark_client_paid(self, number):
        if 1 <= number <= len(self.clients):
            client = self.clients[number - 1]
            client.mark_paid()
            self.save_data()
            print(f"💰 '{client.name}' ka payment PAID mark ho gaya!")
        else:
            print("❌ Galat client number!")

    def show_revenue(self):
        paid = sum(c.price for c in self.clients if c.status == "Paid")
        pending = sum(c.price for c in self.clients if c.status == "Pending")
        print(f"\n📊 Revenue Report -> Paid: ₹{paid} | Pending: ₹{pending}")


# --- Main App Loop ---
agency = Agency("Pawan Web Solutions")

while True:
    print("\n--- PAWAN WEB SOLUTIONS CRM (OOP EDITION) ---")
    print("1. Naya Client Add Karo")
    print("2. Saare Clients Dekho")
    print("3. Client Payment Paid Mark Karo")
    print("4. Revenue Report Dekho")
    print("5. Exit")

    choice = input("Option chuno (1-5): ")

    if choice == "1":
        name = input("Client ka naam: ")
        b_type = input("Business type (Clinic/Gym/Restaurant): ")
        try:
            price = int(input("Website price (₹): "))
            agency.add_client(name, b_type, price)
        except ValueError:
            print("❌ Price sirf numbers mein likho!")

    elif choice == "2":
        agency.show_clients()

    elif choice == "3":
        agency.show_clients()
        if agency.clients:
            try:
                num = int(input("Kis client number ne payment kar di? "))
                agency.mark_client_paid(num)
            except ValueError:
                print("❌ Sahi number daalo!")

    elif choice == "4":
        agency.show_revenue()

    elif choice == "5":
        print("👋 Bye bhai! Saara data clients_data.json mein safe hai.")
        break

    else:
        print("❌ Sirf 1 se 5 ke beech option chuno.")