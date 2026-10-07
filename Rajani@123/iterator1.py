# 1. Write a custom iterator that prints numbers from 1 to N.
class Number:
    def __init__(self,n):
        self.n=n
        self.i=1
    def __iter__(self):
        return self
    def __next__(self):
        if self.i> self.n:
            raise StopIteration
        y=self.i
        self.i+=1
        return y
n=6
obj=Number(n)
for x in obj:
    print(x)