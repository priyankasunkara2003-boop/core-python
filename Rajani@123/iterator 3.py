#3.Implement an iterator that iterates over a string character by character in reverse order.

class Third:

    def __init__(self, name):
        self.name = name
        self.idx = len(self.name) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.idx < 0:
            raise StopIteration
        ch = self.name[self.idx]
        self.idx -= 1
        return ch


name = "priya"
print(len(name))
obj2 = Third(name)

for i in obj2:
    print(i, end="")
print()

