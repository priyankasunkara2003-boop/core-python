# 1. Bank Management System
# Create a Bank class with:
# • balance variable
# • deposit()
# • withdraw()
# • check_balance()
# Create a User class that inherits Bank and displays the user's name. Perform
# deposit, withdrawal, and balance check.
class Bank:
    balance=10000
    def __init__(self,amount):
        self.amount=amount
    def deposit(self,amount):
        self.amount=amount
        if self.amount>0:
            Bank.balance += self.amount
            print("Amount Deposited :",Bank.balance)
        else:
            print("not valid")
    def withdraw(self,amount):
        self.amount=amount
        if self.amount > 0:
            if self.amount <= Bank.balance:
                Bank.balance -= self.amount
                print("Amount Withdraw:", Bank.balance)
            else:
                print("Insufficient Balance")
        else:
            print("Not valid")
    def check_balance(self):
        print("Account Balance",Bank.balance)
class A(Bank):
    def __init__(self,name,amount):
        self.name = name
        super().__init__(amount)
    def di(self):
        print("Username :",self.name)
u1=A("priya",12000)
u1.di()
u1.deposit(100000000)

u1.withdraw(1000)

u1.check_balance()

# u1=A("priya",12000)
# u1.di()
# u1.deposit(100000000)
#
# u1.withdraw(1000)
#
# u1.check_balance()



u2=A("nani",10000)
u2.di()
u2.deposit(100)

u2.withdraw(1000)

u2.check_balance()












