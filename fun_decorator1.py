a = int(input("enter first number "))
b = int(input("enter second number "))

def add(sum):
    def sub(c):
        print("Substraction of numbers is :",(a-b)/c)
        print("Addition of numbers is:",(a+b)/c)
        print("expontiation of numbers is:",(a**b)/c)

        sum(c)
        print("Division of numbers is :",(a/b)*c)
    return sub
@add
def multiply(c):
    print("multiply of numbers is :",a*b/c)

multiply(10)



