# 8. Grocery Shopping System Using Hierarchical Inheritance
# Class 1: Grocery
# • Create methods to return the price of Rice, Sugar, and Oil.
# Class 2: Dmart (inherits Grocery)
# • Create the methods items(), shopping(), and billing().
# • Add 5% GST and apply a 10% discount if the bill is above ₹2000.
# Class 3: Reliance Smart (inherits Grocery)
# • Create the methods items(), shopping(), and billing().
# • Add 5% GST and apply a 15% discount if the bill is above ₹2500.
# Driver Code
# • Ask the user to choose the supermarket and call the shopping() method.
class Grocery:
    def fare(self, item):
        fares = {
            "Rice": 100,
            "Sugar": 200,
            "Oil": 500
        }

        return fares.get(item, "Cab not available")
class Dmart (Grocery):
    def items(self):
        print("GROCERY")
        print("Rice: ₹100")
        print("Sugar: ₹200")
        print("Oil: ₹500")
    def shoping(self):
        self.total=0
        while True:
            self.item=input(" Enter items or done: ")
            if self.item=="done":
                break
            cost = self.fare(self.item)
            if cost!="Cab not available":
                self.total+=cost
                print(f"{self.item} ride added. Fare is ₹{cost}")
            else:
                print("Cab not available")
        self.billing()
    def billing(self):
        gst = self.total * 5 / 100

        amount = self.total + gst

        if self.total > 2000:
            discount = amount * 10 / 100
        else:
            discount = 0

        grand_total = amount - discount

        print("\n----- Dmart BILL -----")
        print(f"Items total : ₹{self.total}")
        print(f"GST (5%)  : ₹{gst}")
        print(f"Discount   : ₹{discount}")
        print(f"Total bill : ₹{grand_total}")
class Reliance_Smart (Grocery):
    def items(self):
        print("GROCERY")
        print("Rice: ₹100")
        print("Sugar: ₹200")
        print("Oil: ₹500")
    def shoping(self):
        self.total=0
        while True:
            self.item=input(" Enter items or done: ")
            if self.item=="done":
                break
            cost = self.fare(self.item)
            if cost!="Cab not available":
                self.total+=cost
                print(f"{self.item} ride added. Fare is ₹{cost}")
            else:
                print("Cab not available")
        self.billing()
    def billing(self):
        gst = self.total * 5 / 100

        amount = self.total + gst

        if self.total > 2500:
            discount = amount * 15 / 100
        else:
            discount = 0

        grand_total = amount - discount

        print("\n----- Reliance Smart  BILL -----")
        print(f"Items total : ₹{self.total}")
        print(f"GST (5%)  : ₹{gst}")
        print(f"Discount   : ₹{discount}")
        print(f"Total bill : ₹{grand_total}")

choice = input("Choose DMART OR smart : ")

if choice.lower() == "dmart":
    u = Dmart()
    u.shoping()


elif choice.lower() == "smart":
    o = Reliance_Smart()

    o.shoping()

else:
    print("Invalid choice")







