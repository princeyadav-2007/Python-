list1 = []
user = int(input("How many employee data do you want to insert = "))

for i in range(user):
    user1 = int(input("Enter data :"))
    list1.append(user1)
tuple1 = tuple(list1)
result = input("Do you want to display result /n 1 yes 2.no")
if (result == "yes"):
    print(tuple1)
else:
    print("Thanks")
l = len(tuple1)
s = 0
j=0
while j < l:
    s += tuple1[j]
    j+=1
print("Total Salary is .",s)
avg = s/user
print("Avgrage salary is : ",avg)
