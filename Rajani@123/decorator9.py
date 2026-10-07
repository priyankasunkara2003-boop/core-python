#9) Negative Result Blocker
def block_negative(func):
    def wrapper(a, b):
        result = func(a, b)
        if result < 0:
            return 0
        return result
    return wrapper
@block_negative

def subtract(a, b):
    return a - b
print(subtract(5, 10))
