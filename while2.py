i = 1
a = int(input("Enter number"))
while i <=10:
    print(i*a)
    i+=1
print("Reverse table")
b = 10
while  b >=0:
    print(b*a)
    b -= 1
print("break statement table")
c = 1
while  c <=10:
    if c==5:
        break
    print(c*a)
    c += 1
print("continue statement table")
d = 10
while  d >=0:
    if d==4:
        continue
    print(d*a)
    d -= 1
