# 9. Write an iterator that returns characters at even indices of a string.

class EvenIndex:
    def __init__(self, name):
        self.text = name
        self.idx = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.idx >= len(self.text):
            raise StopIteration

        ch = self.text[self.idx]
        self.idx += 2
        return ch


name = "priya"

obj = EvenIndex(name)

for ch in obj:
    print(ch)