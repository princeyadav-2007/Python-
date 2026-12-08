print("====+++++++++++++++++Suggest Another chance++++++++++++++++++====")
name = input("Enter your Name")
nm = int(input("Any number"))
def countsdown(n):
    if n <=0:
        print(f"{name} its done bro")
    else:
        print("Another Chance!",n)
        countsdown(n-1)
countsdown(nm)
            
            
