# Q1. Create a class Student that:
# •	Keeps track of the total number of students created.
# •	Determines whether a student passed or failed based on a shared passing mark.
# •	Provides a method to curve marks by increasing everyone’s marks by a percentage.
# •	Has a utility to convert marks (0–100) into letter grades (A, B, C, etc.).
# Demonstrate:
# 1.	Creating multiple students.
# 2.	Applying a grading curve.
# 3.	Displaying updated results with letter grades.
class Student:
    total_students=0
    pass_marks=50
    students=[]
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        Student.total_students+=1
        Student.students.append(self)
    def result(self):
        if self.marks>=Student.pass_marks:
            print("Pass")
        else:
            print("Fail")
    @classmethod
    def curve_marks(cls, percentage):
        for student in cls.students:
            student.marks += student.marks * percentage / 100
    @staticmethod
    def get_grade(marks):
        if marks >= 90:
            return "A"
        elif marks >= 80:
            return "B"
        elif marks >= 70:
            return "C"
        elif marks >= 60:
            return "D"
        else:
            return "F"
s1=Student("Tharani",90)
s2=Student("Tarun",90)
s3=Student("Kanya",85)
Student.curve_marks(46)
print(s1.marks)
print(s2.name,s3.name,s1.name)

s1.result()
print(Student.total_students)

s2.get_grade(90)

