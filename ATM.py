pin = 1234
balance = 100000

def check_balance(balance):
    print(f"\n Your Bank Balance ₹{balance}")

def deposit(balance):
    Amount = int(input("Enter deposit Amount: ₹"))

    if Amount > 0:
        balance += Amount
        print(f" \n ₹{Amount} Deposit successfully !")
    else:
        print("Invalid Amount")
    return balance

def Withdraw(balance):
    Amount = int(input("Enter Withdraw Amount: ₹"))

    if Amount <= 0:
        print("Invalid Amount")
        
    elif Amount <= balance:
        balance -= Amount
        print(f" \n ₹{balance} Withdraw successfully !")
    else:
        print("insufiicient Amount")
    return balance
enter_pin = int(input("Enter YOur pin "))
if enter_pin == pin:

    while True:
        print("\n====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your Choice: ")
        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            balance = Withdraw(balance)
        elif choice=="4":
            print("Thank you for using ATM! ")
            break
        else:
            print("Invalid Choice Try Again")
else:
    print("Incorrect PIN Access Denied")
        
            
