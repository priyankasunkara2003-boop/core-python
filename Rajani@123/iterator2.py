#2.create an iterator that only return even number from a given list:
class Second:
    def __init__(self,numbers):
        self.num=numbers
        self.idx=0
    def __iter__(self):
         return self
    def __next__(self):
        while self.idx < len(self.num):
            num = self.num[self.idx]
            self.idx += 1
            if num % 2 == 0:
                return num
        raise StopIteration

numbers=[1,2,3,4,5,6,7]
obj=Second(numbers)
for i in obj:
    print(i)