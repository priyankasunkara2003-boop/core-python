from functools import reduce
N = [12,33,20,15,8,67]
largest_number=reduce(lambda a,b: a if a > b else b, N)
print("The largest number is: ", largest_number)