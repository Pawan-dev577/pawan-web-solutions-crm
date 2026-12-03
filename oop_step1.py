# 1. Blueprint (Class) banaya
class Client:
    def __init__(self, name, business_type, price):
        self.name = name
        self.business_type = business_type
        self.price = price
        self.status = "Pending"

    # Client ki detail dikhane ka function (Method)
    def show_info(self):
        print(f"Client: {self.name} | Type: {self.business_type} | Fee: ₹{self.price} | Status: {self.status}")

    # Payment milne par status badalne ka function
    def mark_paid(self):
        self.status = "Paid"
        print(f"✅ {self.name} ka status ab PAID ho gaya hai!")
        
    def apply_discount(self, discount):
        self.price = self.price - discount
        print(f"🎉 {self.name} ko ₹{discount} ka discount mila! Nayi Fee: ₹{self.price}")

# 2. Blueprint se 2 asli Objects banaye
client1 = Client("CarePlus Clinic", "Clinic", 5000)
client2 = Client("IronPulse Gym", "Gym", 6000)

# 3. Objects ko use kiya
client1.show_info()
client2.show_info()

print("--- Payment Update ---")
client1.mark_paid()
client1.show_info()
client2.apply_discount(1000)
client2.show_info()
