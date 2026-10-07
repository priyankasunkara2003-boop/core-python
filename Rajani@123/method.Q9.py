#Q9.Create a class BankAccount with:
#class variable bank_name
#instance variables holder and balance
#instance method deposit(amount)
#class method change_bank_name(cls, new_name)
#static method validate_amount(amount) → returns True if amount > 0
#Show transactions and how static + class methods work together

class BankAccount:
    bank_name="SBI"
    def __init__(self,holder,balance):
        self.holder=holder
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        return amount
    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name=new_name
    @staticmethod
    def validate_amount(amount):
        if amount>0:
            return True
        return False

b1=BankAccount("priya",100000000)
b2=BankAccount("Nani",2000000)
print(b1.holder,b1.balance)
print(b2.holder,b2.balance)
print(BankAccount.bank_name)
BankAccount.change_bank_name("Union")
print(BankAccount.bank_name)