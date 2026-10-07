# • Create multi-level inheritance with classes A → B → C,
# each having a method
# display() printing the class name.
# Create object of C and call display(),
# showing method resolution.
class A:
    def display(self):
        print("CLASS A")
class B(A):
    def display(self):
        super().display()
        print("class B")
class C(B):
    def display(self):
        super().display()
        print("class C")
d=C()
d.display()