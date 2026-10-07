# • Create class Employee with an instance method salary(). Create class
# Manager(Employee) that overrides salary() and adds an incentive. Demonstrate
# both outputs.
class Employee:
    def salary(self):
        print("Employee salary is 300")
class Manager(Employee):
    def salary(self):
        print("Employee salary is 300+500=800")
m=Employee()
n=Manager()
m.salary()
n.salary()