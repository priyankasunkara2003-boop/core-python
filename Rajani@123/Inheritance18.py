# 9. Bus Ticket Booking System Using Hierarchical Inheritance
# Class 1: Bus
# • Create methods to return the fare for Sleeper, Semi-Sleeper, and AC
# buses.
# Class 2: RedBus (inherits Bus)
# • Create the methods routes(), booking(), and billing().
# • Add 10% GST and a reservation charge of ₹30.
# Class 3: AbhiBus (inherits Bus)
# • Create the methods routes(), booking(), and billing().
# • Add 10% GST and a reservation charge of ₹20.
# Driver Code
# • Ask the user to choose the platform and call the booking() method.
class Bus:
    def fare(self, bus_type):
        fares = {
            "Sleeper": 1500,
            "Semi-Sleeper": 1000,
            "Ac": 2500
        }

        return fares.get(bus_type, "Cab not available")
class Redbus(Bus):
    def routes(self):
        print("\nREDBUS ROUTES")
        print("Hyderabad -> Bangalore")
        print("Chennai -> Hyderabad")
        print("Vijayawada -> Hyderabad")
    def booking(self):
        self.total=0
        while True:
            self.bus_type=input(" Enter bus type(Sleeper, Semi-Sleeper, AC) or done: ")
            if self.bus_type=="done":
                break
            cost = self.fare(self.bus_type)
            if cost!="Cab not available":
                self.total+=cost
                print(f"{self.bus_type} ride added. Fare is ₹{cost}")
            else:
                print("Type is  not available")
        self.billing()
    def billing(self):
        gst = self.total * 10/ 100
        reservation_charge=30
        amount = self.total + gst+reservation_charge

        if self.total > 2000:
            discount = amount * 10 / 100
        else:
            discount = 0

        grand_total = amount - discount

        print("\n----- Dmart BILL -----")
        print(f"trip fee : ₹{self.total}")
        print(f"GST (5%)  : ₹{gst}")
        print(f"Resevation fee (30)  : ₹{reservation_charge}")
        print(f"Discount   : ₹{discount}")
        print(f"Total bill : ₹{grand_total}")
class Abhibus(Bus):
    def routes(self):
        print("\nREDBUS ROUTES")
        print("Hyderabad -> Bangalore")
        print("Chennai -> Hyderabad")
        print("Vijayawada -> Hyderabad")
    def booking(self):
        self.total=0
        while True:
            self.bus_type=input(" Enter bus type(Sleeper, Semi-Sleeper, AC) or done: ")
            if self.bus_type=="done":
                break
            cost = self.fare(self.bus_type)
            if cost!="Cab not available":
                self.total+=cost
                print(f"{self.bus_type} ride added. Fare is ₹{cost}")
            else:
                print("Type is  not available")
        self.billing()
    def billing(self):
        gst = self.total * 10/ 100
        reservation_charge=20
        amount = self.total + gst+reservation_charge

        if self.total > 2000:
            discount = amount * 10 / 100
        else:
            discount = 0

        grand_total = amount - discount

        print("\n----- Dmart BILL -----")
        print(f"trip fee : ₹{self.total}")
        print(f"GST (5%)  : ₹{gst}")
        print(f"Resevation fee (30)  : ₹{reservation_charge}")
        print(f"Discount   : ₹{discount}")
        print(f"Total bill : ₹{grand_total}")

choice = input("Choose redbus OR abhibus : ")

if choice.lower() == "redbus":
    r = Redbus()
    r.booking()


elif choice.lower() == "abhibus":
    o = Abhibus()

    o.booking()

else:
    print("Invalid choice")







