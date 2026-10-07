#7) Prefix ID Decorator
def add_id(func):
    def wrapper():
        return "ID: " + func()
    return wrapper
@add_id
def get_name():
    return "Ravi"
print(get_name())
