""" Polymorphism Challenge!

Goal:
- Create a base class (Vehicle) with a method move()
- Create child classes (Car, Plane, Boat, Bicycle) that each define move() differently
- Put different vehicle objects in a list and call move() in a loop
- Observe how each object responds with its own behavior (polymorphism)
"""

# 1) Base class with a generic move() method
class Vehicle:
    def __init__(self, name: str):
        # Give each vehicle a simple name (e.g., "Family Car")
        self.name = name

    def move(self) -> str:
        # A generic fallback; typically you'd raise NotImplementedError,
        # but here we keep a simple message for teaching
        return f"{self.name} moves..."

# 2) Subclasses that override move() differently
class Car(Vehicle):
    def move(self) -> str:
        # Car-specific movement
        return f"{self.name}: Driving "

class Plane(Vehicle):
    def move(self) -> str:
        # Plane-specific movement
        return f"{self.name}: Flying "

class Boat(Vehicle):
    def move(self) -> str:
        # Boat-specific movement
        return f"{self.name}: Sailing "

class Bicycle(Vehicle):
    def move(self) -> str:
        # Bicycle-specific movement
        return f"{self.name}: Pedaling "

# 3) Demo loop showing polymorphism
if __name__ == "__main__":
    # Create one object of each subclass with a friendly name
    car = Car("City Runner")
    plane = Plane("Sky Hopper")
    boat = Boat("Sea Breeze")
    bicycle = Bicycle("Road Spinner")

    # Put them together in a single list of Vehicle references
    fleet = [car, plane, boat, bicycle]

    # Iterate through the list and call move()
    # Polymorphism: the same method name ('move') causes different behavior
    for vehicle in fleet:
        print(vehicle.move())
