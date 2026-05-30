def calc(a,b):

    def add():
        return a+b
    def sub():
        return a-b
    def mul():
         return a*b
    def div():
        return a/b
    def mod():
        return a%b
    op = input("Enter op +,-,%,/")
    if op=="+":
        print(add())
    elif op=="-":
        print(sub())
    elif op=="*":
        print(mul())
    elif op=="/":
        print(div())
    elif op=="%":
        print(mod())
a=int(input("Enter"))
b=int(input("Enter"))
calc(a,b)









