from functools import reduce
numbers = [5, 10, 15, 20, 25, 30]
squared = list(map(lambda x: x * x, numbers))
filtered = list(filter(lambda x: x % 5 == 0, squared))
total = reduce(lambda a, b: a + b, filtered)
print("Squared Numbers:", squared)
print("Filtered Numbers:", filtered)
print("Final Sum:", total)
