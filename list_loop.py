list1=[]
n=int(input("How many item you want to add"))
for i in range(n):
    item = input("item name")
    list1.append(item)
l = len(list1)
for x in range(l):
    print(list1[x])
found = input("Do you what to find any iten enter name")
if found in list1:
    print(f"Yes, {found}  is in the  list")
    c = (list1.index(found))+1
    print(f"item, Index is {c}")
else:
    print("no item it not Found")
