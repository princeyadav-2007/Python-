nm = int(input("Erite Factorial namber"))
def fec(n):
    if n==0 or n==1:
        return 1
    else:
        return n * fec(n-1)
print(fec(nm))
c = int(input("Enter number"))
d = int(input("Enter exponent"))
def power(a,b):
    if b==1:
        return a
    else:
        return a**b
print(power(c,d))
            
