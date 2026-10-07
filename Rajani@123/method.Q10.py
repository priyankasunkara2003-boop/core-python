#Q10.Create a class Student with:
#class variable passing_marks = 40
#instance attributes name, marks
#instance method result() → prints pass/fail using class variable
#class method update_passing_marks(cls, new_marks)
#static method grade_category(marks) → returns "A", "B", "C" based on score ranges
#Use all three in a program that:
#1.Creates students
#2.Updates the passing criteria
#3.Displays grade category and result

class Student:
    passing_marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def result(self):
        if self.marks>=40:
            print("Pass")
        else:
            print("Fail")
    @classmethod
    def update_passing_marks(cls,new_marks):
        cls.passing_marks=new_marks
    @staticmethod
    def grade_category(marks):
        if marks>90:
            return "A"
        elif marks>80:
            return "B"
        elif marks>70:
            return "C"
        else:
            return "D"
s1=Student("priya",92)
s2=Student("preethi",70)
print(s1.name,s1.marks)
print(Student.passing_marks)
Student.update_passing_marks(60)
print(Student.passing_marks)
print(Student.grade_category(92))
print(s2.name,s2.marks)
s1.result()
s2.result()

