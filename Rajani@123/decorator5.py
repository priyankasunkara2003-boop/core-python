#5) Uppercase Output
def uppercase(func):
    def wrapper():
        return func().upper()
    return wrapper
@uppercase
def get_msg():
    return "hello world"
print(get_msg())
