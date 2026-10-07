# Q7. Build an Inventory class that:
# •	Tracks the total number of items across all inventories.
# •	Each instance maintains its own stock dictionary ({"item": quantity}).
# •	Provides a method to add or remove stock.
# •	Allows updating a minimum stock threshold globally.
# •	Offers a static checker to verify if a stock level is below threshold.
# Demonstrate:
# 1.Managing multiple inventories.
# 2.Adjusting stock threshold.
# 3.Using static validation inside the instance logic.
class Inventory:
    total_items=0
    threshold=30
    def __init__(self):
        self.stock={}
    def add(self,item,quantity):
        self.stock[item]=quantity
        self.total_items+=1
    def remove(self,item):
        if item in self.stock:
            self.total_items-=1
            del self.stock[item]
    @classmethod
    def update(cls,new):
        cls.threshold=new
    @staticmethod
    def checker(quantity):
        if quantity<=Inventory.threshold:
            return True
        else:
            return False
i1 = Inventory()
i2 = Inventory()

i1.add("Milk", 40)
i1.add("Book", 20)

i2.add("Pen", 50)
i2.add("Bag", 10)

print(i1.stock)
print(i2.stock)

print("Total Items:", Inventory.total_items)

Inventory.update(20)