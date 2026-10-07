# 10. ATM System Using Multiple Inheritance
# Class 1: SBI
# • Create the methods deposit(amount) and check_balance().
# Class 2: UnionBank
# • Create the methods withdraw(amount) and mini_statement().
# Class 3: ATM (inherits SBI and UnionBank)
# • Create the methods menu() and transaction().
# • Allow the user to perform banking operations.
# Driver Code
# • Create an object of the ATM class.
# • Call the transaction() method.
class SBI:
    balance=10000
    def deposit(self,amount):
        self.amount=amount
        SBI.balance+=self.amount
        print(f"Money deposited is {self.amount}")
    def check_balance(self):
        print(f"Balance is {SBI.balance}")
class UnionBank:
    def withdraw(self, amount):
        if amount <= SBI.balance:
            self.amount = amount
            SBI.balance -= amount
            print(f"Money withdrawn: ₹{amount}")
        else:
            print("Insufficient balance")

    def mini_statement(self):
        print(f"Last transaction amount: ₹{self.amount}")
        print(f"Balance: ₹{SBI.balance}")
class ATM (SBI,UnionBank):
    def menu(self):
        print("ATM MENU")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Mini Statement")
        print("5. Exit")
    def transaction(self):
        while True:
            self.menu()
            choice=input("enter ur choice ")
            if choice=="1":
                amount = int(input("Enter deposit amount: "))
                self.deposit(amount)
            elif choice=="2":
                amount=int(input("Enter withdrawel amount: "))
                self.withdraw(amount)
            elif choice=="3":
                self.check_balance()
            elif choice=="4":
                self.mini_statement()
            elif choice=="5":
                print("Thank you Visit again")
                break
            else:
                print("INVALID CHOICE")
a = ATM()

a.transaction()








