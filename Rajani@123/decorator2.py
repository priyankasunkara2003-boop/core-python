#Decorator With Input (Parameters)
def decorator(func):
    def wrapper(name):
        print("Starting...")
        func(name)
        print("Done")
    return wrapper
@decorator
def greet(name):
    print("Hello", name)
greet("Ravi")
