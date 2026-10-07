# 2. Employee Salary System
# Create an Employee class with:
# • emp_name
# • salary
# • display_details()
# Create a Manager class that inherits Employee and adds a bonus(). Display the
# total salary.
class Employee:
    def __init__(self,emp_name,salary):
        self.emp_name=emp_name
        self.salary=salary
    def display_details(self):
        print("Employee Name :",self.emp_name,end=" ")
        print("Employee Salary:", self.salary)
class Manager(Employee):
    def __init__(self,add,emp_name,salary):
        self.add=add
        super().__init__(emp_name,salary)

    def bonus(self):
        self.salary+=self.add
        print("Bonus add :",self.add)
        print("Total salary after bonus",self.salary)
s1=Manager(10000,"Tarun",1000000)
s1.display_details()
s1.bonus()
s1.display_details()






