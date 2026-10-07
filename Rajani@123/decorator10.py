#10) Input Type Validator
def validate(func):
    def wrapper(value):
        if type(value) != str:
            print("Error: Invalid Input Type")
        else:
            func(value)
    return wrapper
@validate
def display(name):
    print("Hello", name)
display(123)