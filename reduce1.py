from functools import reduce
k=['p','y','t','h','o','n']
result=reduce(lambda x,y: x+y,k)
print(result)