# -----------------------------------------
# Assignment 1: Design Your Own Class 🏗️
# -----------------------------------------

# Parent Class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        # Attributes
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery
    
    # Methods
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")

    def charge(self):
        print(f"{self.brand} {self.model} is charging 🔋")


# Child Class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        # Use super() to inherit attributes from Smartphone
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system
    
    # New method unique to GamingPhone
    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} 🎮 with {self.cooling_system} cooling system")


# Example usage
print("=== Assignment 1: Smartphone Example ===")
phone1 = Smartphone("Samsung", "Galaxy S21", "128GB", "4000mAh")
phone1.call("0712345678")
phone1.charge()

gaming_phone = GamingPhone("Asus", "ROG Phone 6", "512GB", "6000mAh", "Liquid Cooling")
gaming_phone.play_game("PUBG")

print("\n")  # Just to separate outputs


# -----------------------------------------
# Activity 2: Polymorphism Challenge 🎭
# -----------------------------------------

class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

class Boat:
    def move(self):
        print("Sailing ⛵")

# Polymorphism in action
print("=== Activity 2: Polymorphism Example ===")
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
