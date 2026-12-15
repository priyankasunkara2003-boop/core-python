d={"apple":100, "banana":40, "cherry":150 }
result = list(filter(lambda x: d[x]>50,d))
print(result)