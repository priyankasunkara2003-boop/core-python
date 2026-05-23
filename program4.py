from functools import reduce
k=['p','y','t','o','n']
result=reduce(lambda x,y: x+y,k)
print(result)