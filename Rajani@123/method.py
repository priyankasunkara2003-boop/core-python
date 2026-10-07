#Q1. Create a class Student with instance attributes name and marks.
#Add an instance method is_passed() that returns True if marks > 40.
#Then create 2 student objects and print whether each has passed or failed.

class Student:
    total_students=0
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        Student.total_students+=1
    def is_passed(self):
        if self.marks >40:
            print("Passed")
        else:
            print("Failed")
s1=Student("priya",92)
s2=Student("preethi",40)
s1.is_passed()
s2.is_passed()
