# Q3. Create an Employee class that:
# •	Keeps a minimum experience required for promotion (shared across all employees).
# •	Stores employee name, experience, and department.
# •	Has a method to check eligibility for promotion.
# •	Provides a function to update promotion criteria globally.
# •	Offers a general tool that checks if a given department is valid (like “HR”, “Tech”, “Admin”).
# Demonstrate:
# 1.	Creating employees from different departments.
# 2.	Changing promotion criteria.
# 3.	Displaying eligibility results and department validation.
class Employee:
    min_exp=5
    def __init__(self,name, experience,department):
        self.name=name
        self.experience=experience
        self.department=department
    def eligibility(self):
        if self.experience>=Employee.min_exp:
            print("Eligible for promotion.")
        else:
            print("Not eligible for promotion.")
    @classmethod
    def update_promotion(cls,new):
        Employee.min_exp=new

    @staticmethod
    def is_valid_department(dept):
        valid_departments = ["HR", "Tech", "Admin"]
        return dept in valid_departments

e1=Employee("Tharani",4,"Tech")
e2=Employee("Tarun",0,"non tech")
e3=Employee("Harshini",7,"Hr")
print(e1.name,e1.experience,e1.department)
print(e2.name,e2.experience,e2.department)
print(e3.name,e3.experience,e3.department)
print(e1.eligibility())
print(e2.eligibility())
print(e3.eligibility())
print(Employee.is_valid_department("Tech"))