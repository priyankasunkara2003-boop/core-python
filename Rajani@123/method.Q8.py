#Q8.Create a class Course with:
#class variable total_students
#instance variable student_name
#instance method enroll() → increments total_students
#class method show_total(cls) → prints total students
#static method is_eligible(age) → returns True if age ≥ 18

class Course:
    total_students=0
    def __init__(self,student_name):
        self.student_name=student_name
    def enroll(self):
        Course.total_students+=1
    @classmethod
    def show_total(cls):
        print(Course.total_students)
    @staticmethod
    def is_eligible(age):
        if age>=18:
            return True
        return False
s1=Course("priya")
s2=Course("aliya")
s1.enroll()
s2.enroll()
print(Course.total_students)
print(Course.is_eligible(20))
print(s1.student_name)

