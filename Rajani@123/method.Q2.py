#Q2. Create a class Employee with attributes name and company_name = "TechCorp".
#Add a class method change_company(cls, new_name) to update the company name for all employees.
#Demonstrate how this change affects all instances.

class Employee():
    company_name="Techcorp"
    def __init__(self,emp_name):
        self.emp_name=emp_name
    @classmethod
    def change_company(cls,new_name):
        cls.company_name=new_name

print(Employee.company_name)
Employee.change_company("Wipro")
print(Employee.company_name)


