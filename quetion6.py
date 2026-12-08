print("List Method")
list1 = []
for i in range(1,6):
    item = input(f"Enter item {i}: ")
    list1.append(item)
list1.sort()
print("Sorted list :",list1)
