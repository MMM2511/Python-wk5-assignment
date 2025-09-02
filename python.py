class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def move(self):
        raise NotImplementedError("Subclass must implement move()")

    def info(self):
        print(f"Vehicle: {self.brand} {self.model}")
class Car(Vehicle):
    def __init__(self, brand, model, fuel_capacity):
        super().__init__(brand, model)
        self.__fuel_capacity = fuel_capacity  # Encapsulation
    
    def move(self):
        print(f"{self.brand} {self.model} is Driving 🚗")

    def refuel(self, liters):
        print(f"Refueling {self.brand} {self.model} with {liters} liters...")
    
    def get_fuel_capacity(self):
        return self.__fuel_capacity

class Plane(Vehicle):
    def __init__(self, brand, model, wingspan):
        super().__init__(brand, model)
        self.wingspan = wingspan
    
    def move(self):
        print(f"{self.brand} {self.model} is Flying ✈️")
class Boat(Vehicle):
    def __init__(self, brand, model, max_speed):
        super().__init__(brand, model)
        self.max_speed = max_speed
    
    def move(self):
        print(f"{self.brand} {self.model} is Sailing 🛥️")
car1 = Car("Toyota", "Corolla", 50)
plane1 = Plane("Boeing", "747", "60m")
boat1 = Boat("Yamaha", "WaveRunner", "90km/h")
print("Fuel Capacity of Car:", car1.get_fuel_capacity(), "Liters")
vehicles = [car1, plane1, boat1]
for v in vehicles:
    v.info()
    v.move()
    print("-" * 30)
