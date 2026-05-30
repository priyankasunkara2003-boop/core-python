import functools
def Dec(func):
    def Inner():
         func()
    return Inner
@Dec
def fun():
    "This is Destiny"
    print("Hello")
print(fun.__doc__)
print(fun.__doc__)








