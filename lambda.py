a = lambda a: a+5
print(a(5))
b = lambda a,b: a*b
print(b(3,7))
print("Check even and odd through Lambda")
x = int(input("Enter any Nunber : "))
c = lambda x: "Even" if x % 2 == 0 else "Odd"
print(c(x))
a = int(input("Enter any number /1st"))
b = int(input("Enter any number /2nd"))
c= lambda a, b: "1st is Big " if a>b "2nd is Big" elif b>a else "Equal"
print(c(a,b))
