# 4. Write an iterator that yields elements of a list with their index (don’t use enumerate).

class fourth:

    def __init__(self, numbers):
        self.num = numbers
        self.idx = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.idx < len(self.num):
            current_idx = self.idx
            val = self.num[self.idx]
            self.idx += 1
            return {current_idx: val}
        raise StopIteration


numbers = [3, 5, 1, 7, 2, 8, 9, 0]

obj3 = fourth(numbers)

for values in obj3:
    print(values)
