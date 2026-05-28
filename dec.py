def dec(func):
    def inner(x, y):
        func(x, y)
        print(f"func: {func}")
        print(f"inner: {inner}")
    return inner
@dec
def fun(a, b):
    print(a, b)
    print(a + b)
fun(10, 20)