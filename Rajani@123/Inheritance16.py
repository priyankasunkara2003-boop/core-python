# 7. Cab Booking System Using Hierarchical Inheritance
# Class 1: Cab
# • Create methods to calculate the fare for Bike, Auto, and Car rides.
# Class 2: Uber (inherits Cab)
# • Create the methods menu(), booking(), and billing().
# • Add 10% GST and apply a 15% discount if the bill is above ₹1000.
# Class 3: Ola (inherits Cab)
# • Create the methods menu(), booking(), and billing().
# • Add 12% GST and apply a 20% discount if the bill is above ₹1500.
# Driver Code
# • Ask the user to choose Uber or Ola and call the booking() method.



class Cab:
    def fare(self, cab_type):
        fares = {
            "Bike": 100,
            "Auto": 200,
            "Car": 500
        }

        return fares.get(cab_type, "Cab not available")
class Uber (Cab):
    def menu(self):
        print("UBER")
        print("Bike: ₹100")
        print("Auto: ₹200")
        print("Car: ₹500")
    def booking(self):
        self.total=0
        while True:
            self.cab_type=input(" Enter cab type (Bike/Auto/Car) or done: ")
            if self.cab_type=="done":
                break
            cost = self.fare(self.cab_type)
            if cost!="Cab not available":
                self.total+=cost
                print(f"{self.cab_type} ride added. Fare is ₹{cost}")
            else:
                print("Cab not available")
        self.billing()
    def billing(self):
        gst = self.total * 10 / 100

        amount = self.total + gst

        if self.total > 1000:
            discount = amount * 15 / 100
        else:
            discount = 0

        grand_total = amount - discount

        print("\n----- UBER BILL -----")
        print(f"Ride total : ₹{self.total}")
        print(f"GST (10%)  : ₹{gst}")
        print(f"Discount   : ₹{discount}")
        print(f"Total bill : ₹{grand_total}")
class Ola(Cab):
    def menu(self):
        print("Ola")
        print("Bike: ₹100")
        print("Auto: ₹200")
        print("Car: ₹500")
    def booking(self):
        self.total=0
        while True:
            self.cab_type=input( "Enter cab type (Bike/Auto/Car) or done: ")
            if self.cab_type=="done":
                break
            cost = self.fare(self.cab_type)
            if cost!="Cab not available":
                self.total+=cost
                print(f"{self.cab_type} ride added. Fare is ₹{cost}")
            else:
                print("Cab not available")
        self.billing()
    def billing(self):
        gst = self.total * 12 / 100

        amount = self.total + gst

        if self.total > 1500:
            discount = amount * 20 / 100
        else:
            discount = 0

        grand_total = amount - discount

        print("\n----- OLA BILL -----")
        print(f"Ride total : ₹{self.total}")
        print(f"GST (12%)  : ₹{gst}")
        print(f"Discount   : ₹{discount}")
        print(f"Total bill : ₹{grand_total}")
choice = input("Choose Uber or Ola: ")

if choice.lower() == "uber":
    u = Uber()
    u.menu()
    u.booking()

elif choice.lower() == "ola":
    o = Ola()
    o.menu()
    o.booking()

else:
    print("Invalid choice")







