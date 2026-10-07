#a=[[1,2],[3,4],[5,6]]
#k=list(map(lambda x:x+[5],a))
#print(a)
def greet(name):
    print(f"Hello, {name}!")
say_hello = greet         # No () — we store the function itself, not its result
say_hello("Alice")# Hello, Alice