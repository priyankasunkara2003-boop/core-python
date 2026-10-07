# • Create class A with method show().
# Create class B(A) that overrides show() and
# also calls the parent method using super().
class A:
    def show(self):
        print("CLASS A SHOW ")
class B(A):
    def show(self):
        super().show()
        print("class B show")
d=B()
d.show()