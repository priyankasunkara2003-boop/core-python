# 5. Write a generator that yields digits from an integer one by one.

def digits(num):
    temp = num
    while temp != 0:
        digit = temp % 10
        yield digit
        temp //= 10


for i in digits(23456):
    print(i)

