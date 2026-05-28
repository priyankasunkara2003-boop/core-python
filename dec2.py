def dec(fun):
    def inner(x, y):
        fun(x + y, x / y)
        print("Ending")
    return inner
@dec
def fun2(a, b):
    print(a + b)
fun2(10, 20)