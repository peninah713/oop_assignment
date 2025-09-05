# -------------------------------
# Assignment 1: Design Your Own Class! 🏗️
# -------------------------------

# Base Class
class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.__price = price  # private attribute (encapsulation)

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def get_price(self):
        return f"The price is ${self.__price}"


# Inherited Class
class Smartwatch(Smartphone):
    def __init__(self, brand, model, price, strap_color):
        super().__init__(brand, model, price)
        self.strap_color = strap_color

    def track_steps(self, steps):
        print(f"{self.brand} {self.model} tracked {steps} steps today! 🚶")


# -------------------------------
# Activity 2: Polymorphism Challenge 🎭
# -------------------------------

class Car:
    def move(self):
        print("🚗 Driving on the road")

class Plane:
    def move(self):
        print("✈️ Flying in the sky")

class Boat:
    def move(self):
        print("🚤 Sailing on water")


# -------------------------------
# Main Program (Testing Everything)
# -------------------------------

print("\n--- Assignment 1: Classes, Inheritance & Encapsulation ---")
phone = Smartphone("Samsung", "S24", 1200)
print(phone.get_price())
phone.call("0758912845")

watch = Smartwatch("Apple", "Watch Ultra", 800, "Black")
watch.track_steps(5000)
print(watch.get_price())

print("\n--- Activity 2: Polymorphism Challenge ---")
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
