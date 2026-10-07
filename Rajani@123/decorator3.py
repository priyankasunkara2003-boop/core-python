#3) Result Doubler
def double_result(func):
    def wrapper():
        result = func()
        return result * 2
    return wrapper
@double_result
def marks():
    return 25
print(marks())

