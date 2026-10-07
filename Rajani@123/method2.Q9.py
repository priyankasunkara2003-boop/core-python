#Q10. Create a class Member that:
#Has a shared BMI limit for “fit” status.
#Each member stores name, height, weight.
#Has a method to calculate BMI and check fit status.
#Provides a function to update BMI limit for all members.
#Offers a tool to check if height and weight entered are valid numbers.
#Demonstrate:
#1.Creating multiple members.
#2.Updating BMI standard.
#3.Displaying fit status and input validity.

class Member:
    bmi_limit = 25

    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

    def check_bmi(self):
        bmi = self.weight / (self.height ** 2)
        print("BMI:", bmi)

        if bmi <= Member.bmi_limit:
            print("Fit")
        else:
            print("Not Fit")

    @classmethod
    def update(cls, new_limit):
        cls.bmi_limit = new_limit

    @staticmethod
    def valid(height, weight):
        if height > 0 and weight > 0:
            return True
        else:
            return False


m1 = Member("Sweety", 1.65, 55)
m2 = Member("Rahul", 1.70, 80)

print("Member 1")
m1.check_bmi()

print("\nMember 2")
m2.check_bmi()

Member.update(30)

print("\nAfter Updating BMI Limit")
m1.check_bmi()
m2.check_bmi()

print("\nValidation")
print(Member.valid(1.65, 55))
print(Member.valid(-1.70, 80))