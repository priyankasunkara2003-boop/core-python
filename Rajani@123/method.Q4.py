#Q4. Create a class Car with:
#instance attribute mileage
#class attribute wheels = 4
#Add an instance method display_specs() that prints mileage and wheels.
#Then change wheels using a class method, and print again.
from priya import add


class Car:
    wheels=4
    def __init__(self,millage):
        self.millage=millage
    def display_specs(self):
        print(self.millage)
        print(Car.wheels)
    @classmethod
    def change(cls,add):
        cls.wheels+=add
c1=Car(20)
c1.display_specs()



