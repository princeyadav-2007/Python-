balance = 10000
print("-- Welcome to ATM --")
setpin = int(input("Create your pin"))
print("Pin Createed successfully")

pin = int(input("Enter your pin"))
if(pin == setpin):
    print("/n1.Check Bankbalance")
    print("2. Withdraw money")
    choice = int(input("Enter your choice"))
    if choice==1:
        print("your Bank balance is: ",balance)
    elif choice == 2:
        amount = int(input("Enter withdrawal Amount"))
        if amount <= 0:
            print("Invalid Amount")
        elif amount <=balance:
            balance = balance - amount
            print("Withdrawal Successfully")
            print("Withdraw amount:",amount)
            print("Remainning Balance", balance)
        else:
            print("Insufficient balance!")
    else:
        print("Invalid Choice")
else:
    print("Invalid pin")
