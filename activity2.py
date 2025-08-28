# Parent Class
class Vehicle:
    def move(self):
        print("The vehicle is moving...")


# Child Classes
class Car(Vehicle):
    def move(self):
        print("🚗 Car is driving on the road!")


class Plane(Vehicle):
    def move(self):
        print("✈️ Plane is flying in the sky!")


class Boat(Vehicle):
    def move(self):
        print("🚤 Boat is sailing on water!")


# Main program
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
