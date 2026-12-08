def student(age,name="Prince"):
    print("Welcome", name ,"Age ",age)

student(18)
student("Rahul")

def student(**details):
    print(details)

student(name="Prince", age=21, city="Delhi")
add = lambda a, b: a+b
print(add(5,3))
def order(*products, **details):

    print("Your Products:")

    for product in products:
        print("-", product)

    print("\nCustomer Details:")

    for key, value in details.items():
        print(key, ":", value)


order(
    "Gaming Mouse",
    "Keyboard",
    "Headphones",
    name="Prince",
    city="Delhi",
    payment="UPI"
)
