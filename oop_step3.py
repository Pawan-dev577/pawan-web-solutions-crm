class Client:
    def __init__(self, name, business_type, price):
        self.name = name
        self.business_type = business_type
        self.price = price
        self.status = "Pending"

    def mark_paid(self):
        self.status = "Paid"

    def show_info(self):
        print(f"- {self.name} ({self.business_type}) | ₹{self.price} | {self.status}")


# Nayi Class: Poori Agency ko manage karne ke liye
class Agency:
    def __init__(self, agency_name):
        self.agency_name = agency_name
        self.clients = []  # Saare Client objects is list mein rahenge

    def add_client(self, client):
        self.clients.append(client)
        print(f"➕ {client.name} ko {self.agency_name} mein add kiya gaya.")

    def show_all_clients(self):
        print(f"\n=== {self.agency_name} — Total Clients: {len(self.clients)} ===")
        for c in self.clients:
            c.show_info()

    def total_paid_revenue(self):
        total = 0
        for c in self.clients:
            if c.status == "Paid":
                total += c.price
        print(f"\n💰 Total Paid Revenue: ₹{total}")


# --- Program Chalate Hain ---
my_agency = Agency("Pawan Web Solutions")

c1 = Client("CarePlus Clinic", "Clinic", 5000)
c2 = Client("IronPulse Gym", "Gym", 6000)
c3 = Client("Spice & Aroma", "Restaurant", 7000)

my_agency.add_client(c1)
my_agency.add_client(c2)
my_agency.add_client(c3)

# Do clients ne payment kar di
c1.mark_paid()
c3.mark_paid()

my_agency.show_all_clients()
my_agency.total_paid_revenue()