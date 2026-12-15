st='XACVIUOHEaneiyoju'
def fun(x):
    vowels = "AEIOUaeiou"
    return x not in vowels
print(list(filter(fun, st)))