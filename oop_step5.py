# Parent Class
class Client:
    def __init__(self, name, website_fee):
        self.name = name
        self.website_fee = website_fee

    def total_bill(self):
        return self.website_fee


# Child Class (Client se saare features inherit karegi)
class PremiumClient(Client):
    def __init__(self, name, website_fee, monthly_ads_fee):
        super().__init__(name, website_fee)  # Parent ka init call kiya
        self.monthly_ads_fee = monthly_ads_fee

    # Method Overriding: Bill nikalne ka apna updated tarika
    def total_bill(self):
        return self.website_fee + self.monthly_ads_fee


# Test karte hain
normal_client = Client("CarePlus Clinic", 5000)
vip_client = PremiumClient("IronPulse Gym", 6000, 3000)

print(f"{normal_client.name} Total Bill: ₹{normal_client.total_bill()}")
print(f"{vip_client.name} (VIP) Total Bill: ₹{vip_client.total_bill()}")