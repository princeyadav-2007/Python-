
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

def add(func):
    def sub(*args):

        print("Subtraction:", a - b)

        func(*args)

        for i in args:
            print("Division:", (a / i))

    return sub


@add
def multiply(*args):
    result = 1

    for i in args:
        result = result * i

    print("Multiplication:", result)


multiply(10, 20, 30, 40)
