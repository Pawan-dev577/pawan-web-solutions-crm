class Client:
    def __init__(self, name: str, fee: int):
        self.name = name
        self.fee = fee
        self.status = "Pending"

    def mark_paid(self):
        self.status = "Paid"
        print(f"[SUCCESS] {self.name} ne ₹{self.fee} pay kar diye hain!")

    def apply_discount(self, percent: int):
        if 0 < percent <= 50:
            discount = (self.fee * percent) // 100
            self.fee -= discount
            print(f"[DISCOUNT] {self.name} ki nayi fee: ₹{self.fee}")
        else:
            print("[ERROR] 50% se zyada discount allowed nahi hai!")


# Inheritance: VIPClient ko Client ke saare features + extra support milta hai
class VIPClient(Client):
    def __init__(self, name: str, fee: int, manager: str):
        super().__init__(name, fee)
        self.manager = manager

    def show_vip_badge(self):
        print(f"⭐ VIP Client: {self.name} | Fee: ₹{self.fee} | Manager: {self.manager}")


# Objects banakar test karte hain
c1 = Client("Alwar Dental", 6000)
c1.apply_discount(10)
c1.mark_paid()

print("-" * 40)

vip = VIPClient("City Hospital", 25000, "Pawan")
vip.show_vip_badge()
vip.mark_paid()