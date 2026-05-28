numbers = [1, 2, 3]
result1 = list(map(str, numbers))
result2 = list(map(lambda x: str(x), numbers))
print("map(str, numbers):")
print(result1)
print("\nmap(lambda x: str(x), numbers):")
print(result2)