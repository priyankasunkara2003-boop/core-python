#6) Call Counter
def counter(func):
    count = 0
    def wrapper():
        nonlocal count
        count += 1
        print("Called", count, "time")
        func()
    return wrapper
@counter
def show():
    print("Running")
show()
show()
