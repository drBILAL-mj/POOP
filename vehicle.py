# Base class (optional for structure)
class Vehicle:
    def move(self):
        pass  # Placeholder for subclasses to override


# Subclasses with unique move() implementations
class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")


class Plane(Vehicle):
    def move(self):
        print("Flying through the sky ✈️")


class Bicycle(Vehicle):
    def move(self):
        print("Pedaling along the path 🚲")


class Boat(Vehicle):
    def move(self):
        print("Sailing across the water 🚤")


# Function to demonstrate polymorphism
def travel(vehicle):
    vehicle.move()


# 🧪 Example usage
vehicles = [Car(), Plane(), Bicycle(), Boat()]

for v in vehicles:
    travel(v)