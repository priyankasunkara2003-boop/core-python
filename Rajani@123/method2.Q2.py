# Q2. Design a class Product that:
# •	Maintains a base tax rate applicable to all products.
# •	Each product has a name and base price.
# •	Has a method to compute final price including tax.
# •	Can change tax rate for all products using one method.
# •	Includes a function to check whether a given price is valid or not (non-negative and realistic).
# Demonstrate:
# 1.	Creating multiple products.
# 2.	Changing the tax rate.
# 3.	Showing updated prices and validity checks.
class Product:
    base_tax_rate=2
    def __init__(self,product_name,price):
        self.product_name=product_name
        self.price=price

    def final_price(self):
        return self.price + (self.price * Product.base_tax_rate / 100)
    @classmethod
    def change_tax_rate(cls,new_tax):
        Product.base_tax_rate=new_tax
    @staticmethod
    def valid(price):
        return price>0
p1= Product("Biscute",5)
p2=Product("Cake",25)
print(p1.valid(5))
print(p1.product_name)
print(p2.price)
Product.change_tax_rate(10)
print(Product.base_tax_rate)
print(p1.final_price())




