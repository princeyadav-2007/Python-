chandu = []
num=int(input("How much item do you want to add"))
i=1
for i in range(num):
    a = input(f"Enter item name {i} = ")
    chandu.append(a)
a=tuple(chandu)
print(a)
