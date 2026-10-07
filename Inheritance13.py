# 4. Food Ordering System Using Multilevel Inheritance
# Class 1: Restaurant
# • Create a method menu(item) that returns the price of the selected food
# item.
# Class 2: FoodCourt (inherits Restaurant)
# Create the following methods:
# • display_menu() – Display the available food items.
# • order() – Accept the food item from the user and allow multiple orders.
# • billing() – Display the total bill and add a packing charge of ₹20.
# Class 3: Customer (inherits FoodCourt)
# • Create an object of the Customer class.
# • Call the order() method.



class Restaurant:
    def __init__(self):
        self.foods= {
            "Prawn fry": 250,
            "Briyani": 150,
            "Chicken Fry": 200,
            "Coffee": 80
        }

    def menu(self,item):
        return self.foods.get(item, "Item not available")
class FoodCourt (Restaurant):
    def display_menu(self):
        print("Menu")
        print("Prawn fry: 250")
        print("Briyani: 150")
        print("Chicken Fry: 200")
        print("Coffee: 80")

    def order(self):
        self.total=0
        while True:
            item=input("Enter food item  / done to finsh:")
            if item .lower()=="done":
                break
            price=self.menu(item)
            if price!="Item not available":
                self.total+=price
                print(f"{item} is added price is {price}")
            else:
                print("Item not available")
        self.billing()
    def billing(self):
        packing_charge=20
        grand_total = self.total + packing_charge

        print("\nTOTAL BILL")
        print(f"Food total      : ₹{self.total}")
        print(f"Packing charge  : ₹{packing_charge}")
        print(f"Total bill      : ₹{grand_total}")

class Customer (FoodCourt):
    pass
c=Customer()
c.display_menu()
c.order()






