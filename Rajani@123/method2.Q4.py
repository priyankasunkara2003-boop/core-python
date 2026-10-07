# Q4. Build a Loan class that:
# •	Has a common interest rate for all loans.
# •	Each object stores borrower name and principal.
# •	Calculates total payable amount.
# •	Provides a function to update the interest rate.
# •	Provides a static function to check loan eligibility (e.g., salary > certain threshold).
# Demonstrate:
# 1.	Creating multiple loan accounts.
# 2.	Updating interest rates.
# 3.	Checking eligibility and total repayment for borrowers.
class Loan:
    interest_rate=10
    def __init__(self,name,principal):
        self.name=name
        self.principal=principal
    def total(self,payable):
        payable=self.principal*(Loan.interest_rate/100)
        return payable
    @classmethod
    def rate(cls,new_rate):
        Loan.interest_rate=new_rate
    @staticmethod
    def eligibility(salary):
        return salary>20000
l1=Loan("Tharani",20000)
l2=Loan("Tarun",1000)
print(l1.total(3000))
Loan.rate(20)
print((Loan.interest_rate))
print(Loan.eligibility(10000000))