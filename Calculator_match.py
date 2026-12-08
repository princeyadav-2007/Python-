print("===== SIMPLE CALCULATOR =====")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

match operator:
    case "+":
        print("Sum of Number is :",num1+num2)
    case "-":
        print("Sum of Number is :",num1-num2)
    case "*":
        print("Sum of Number is :",num1*num2)
    case "/":
        print("Sum of Number is :",num1/num2)
    case "**":
        print("Sum of Number is :",num1**num2)
    case _:
        print("Invalid Choice !")
