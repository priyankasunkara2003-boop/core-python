# • Create class Person with a constructor __init__(name).
# Create class
# Student(Person) with constructor __init__(name, roll).
# Use super() to call the
# parent constructor.
class Person:
    def __init__(self,name):
        self.name=name
class Student(Person):
    def __init__(self,name, roll):

        super().__init__(name)
        self.roll=roll
c1=Student("priya",2)

c2=Student("nani",1)
print(c1.name)
print(c1.roll)
print(c2.name)
print(c2.roll)

