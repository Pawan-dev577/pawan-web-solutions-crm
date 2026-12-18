import time

class Vehicle:
    def __init__(self, license_plate, v_type):
        self.license_plate = license_plate
        self.v_type = v_type  # "BIKE", "CAR", "TRUCK"

class ParkingLot:
    def __init__(self, bike_spots, car_spots, truck_spots):
        self.spots = {
            "BIKE": bike_spots,
            "CAR": car_spots,
            "TRUCK": truck_spots
        }
        self.rates_per_sec = {
            "BIKE": 10,
            "CAR": 20,
            "TRUCK": 50
        }
        # parked_vehicles: license_plate -> (v_type, entry_time)
        self.parked = {}

    def park_vehicle(self, vehicle):
        v_type = vehicle.v_type
        if self.spots[v_type] > 0:
            self.spots[v_type] -= 1
            self.parked[vehicle.license_plate] = (v_type, time.time())
            print(f"[PARKED] {v_type} ({vehicle.license_plate}) park ho gayi. Baki {v_type} spots: {self.spots[v_type]}")
            return True
        else:
            print(f"[FULL] Sorry! {v_type} ke liye koi jagah khali nahi hai ({vehicle.license_plate}).")
            return False

    def unpark_vehicle(self, license_plate):
        if license_plate not in self.parked:
            print(f"[ERROR] Gaadi {license_plate} yahan parked nahi hai!")
            return None

        v_type, entry_time = self.parked.pop(license_plate)
        self.spots[v_type] += 1

        # कम से कम 1 यूनिट समय का बिल (demo के लिए)
        duration = max(1, int(time.time() - entry_time))
        fee = duration * self.rates_per_sec[v_type]
        print(f"[EXIT] {v_type} ({license_plate}) nikal gayi. Total Fee: Rs {fee}. Khali {v_type} spots: {self.spots[v_type]}")
        return fee

# Test: 1 Bike, 2 Car, 1 Truck spot
lot = ParkingLot(bike_spots=1, car_spots=2, truck_spots=1)

c1 = Vehicle("RJ-02-AB-1234", "CAR")
c2 = Vehicle("RJ-02-CD-5678", "CAR")
c3 = Vehicle("RJ-14-XY-9999", "CAR")  # यह फुल होने पर रिजेक्ट होगी

lot.park_vehicle(c1)
lot.park_vehicle(c2)
lot.park_vehicle(c3)

time.sleep(1.1)  # थोड़ा इंतज़ार ताकि टाइम के हिसाब से फ़ीस दिखे
lot.unpark_vehicle("RJ-02-AB-1234")
lot.park_vehicle(c3)  # अब जगह खाली होने पर c3 पार्क हो जाएगी!