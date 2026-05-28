def cal():

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = input("Enter operator (+, -, *, /): ")

    def add():
        return a + b

    def sub():
        return a - b

    def mul():
        return a * b

    def div():
        return a / b

    if c == '+':
        print("Result =", add())

    elif c == '-':
        print("Result =", sub())

    elif c == '*':
        print("Result =", mul())

    elif c == '/':
        print("Result =", div())

    else:
        print("Invalid Operator")


# Function call
cal()