# • Create two classes Father and Mother, both defining
# a method skills(). Create
# class Child(Father, Mother) and check which
# skills() runs using MRO.
class Father:
    def skills(self):
        print("Racing")

class Mother:
    def skills(self):
        print("Cooking")
class Child(Father, Mother):
    pass
c=Child()
c.skills()
print(Child.mro())

