from functools import reduce
n=[1,2,3,4,5]
result=reduce(lambda x: x*3,n)
print(result)