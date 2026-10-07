# 1. Student Result System
# Create a Student class with:
# • Name
# • marks
# • display_marks()
# Create a Result class that inherits Student and calculates whether the student has
# passed or failed.
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display_marks(self):
        print(f"Student Name is {self.name} and the marks scored are {self.marks}")
class Result(Student):
    def __init__(self,name,marks):
        super().__init__(name,marks)
    def re(self):
        if self.marks>35:
            print(f"{self.name} Passed with {self.marks}")
        else:
            print(f" {self.name} Failed")
s1=Result("Tarun",100)

s1.display_marks()
s1.re()
