# 6. Online Course Enrollment System Using Multilevel Inheritance
# Class 1: Course
# • Create a method fee(course) that returns the course fee.
# Class 2: Academy (inherits Course)
# Create the following methods:
# • courses() – Display available courses.
# • enroll() – Allow the user to enroll in multiple courses.
# • billing() – Display the total fee and add a registration fee of ₹1
# Class 3: Student (inherits Academy)
# • Create an object and call the enroll() method.
class Course:
    def __init__(self):
        self.course_list={
            "AIML":100000,
            "CYBER SECURITY":500000,
            "PYTHON FULLSTACK":40000,
            "JAVA FULLSTACK":400000
        }
    def fee(self,course):
        return self.course_list.get(course,"NOT IN LIST")
class Academy (Course):
    def courses(self):
        print("COURSE LIST")
        print("AIML:100000")
        print("CYBER SECURITY:500000")
        print("PYTHON FULLSTACK:40000")
        print("JAVA FULLSTACK:400000")
    def enroll(self):
        self.total_fee=0
        while True:
            course=input("Enter courses or done to finish")
            if course.lower()=="done":
                break
            fee_cost=self.fee(course)
            if fee_cost!="NOT IN LIST":
                self.total_fee+=fee_cost
                print(f"{course} is added with fee of {fee_cost}")
            else:
                print("Course not available")
        self.billing()
    def billing(self):
        registration_fee=1
        grand_total=self.total_fee +registration_fee
        print("TOTAL BILL")
        print(f"Course total :{self.total_fee}")
        print(f"registration_fee :{registration_fee}")
        print(f"Total: {grand_total}")
class Student (Academy):
    pass
s=Student()
s.courses()
s.enroll()

