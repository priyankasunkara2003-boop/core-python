# • Create class University with a class variable and a class method. Inherit it
# into class College and access the parent’s class variable from the child class.
from sys import displayhook


class University:
    total_colleges=100
    Uni_name="ANU"
    # def __init__(self,name,roll):
    #     self.name=name
    #     self.roll=roll
    @classmethod
    def change_name(cls,new):
        University.Uni_name=new

class College(University):
    def display(self):
        print(f"University name : {University.Uni_name}")

        print(f"Total colleges : {University.total_colleges}")
d=College()
d.display()
d.change_name("JNTUK")

print("\nAfter changing the university name:")
d.display()