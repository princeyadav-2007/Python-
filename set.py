set1 = {"prince","chandan","rahul","himanshu","deepak","sushil"}
print(set1)
for i in set1:
    print(i)
intpu = input("Do you want convert set in to /n 1.list 2.tuple")
if intpu == "list":
    list1 = list(set1)
    print(list1)
    for j in list1:
        print(j)
elif intpu == "tuple":
    tuple1=tuple(set1)
    print(tuple1)
    for j in tuple1:
        print(j)
else:
    print("Thanku")
