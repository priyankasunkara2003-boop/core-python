# • Implement hierarchical inheritance using a base class Vehicle
#     and two child
# classes Car and Bike, each defining a method wheels()

class Vehicle:
    def start(self):
        print("parent class")
class Car(Vehicle):
    def wheels(self):
        print("CHILD 1")
class Bike(Vehicle):
    def wheels(self):
        print("CHILD 2")
d=Car()
d.wheels()
d.start()
f=Bike()
f.wheels()
f.start()