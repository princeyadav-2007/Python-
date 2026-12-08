
balance = 10000
pin = 1234

# Function: Check Balance
def check_balance(balance):
    print(f"\nYour current balance is: ₹{balance}")


# Function: Deposit Money
def deposit(balance):
    amount = int(input("Enter deposit amount: ₹"))

    if amount > 0:
        balance += amount
        print(f"₹{amount} deposited successfully!")
    else:
        print("Invalid amount!")

    return balance


# Function: Withdraw Money
def withdraw(balance):
    amount = int(input("Enter withdrawal amount: ₹"))

    if amount <= 0:
        print("Invalid amount!")
    elif amount <= balance:
        balance -= amount
        print(f"₹{amount} withdrawn successfully!")
    else:
        print("Insufficient balance!")

    return balance


# PIN Verification
entered_pin = int(input("Enter your ATM PIN: "))

if entered_pin == pin:

    while True:
        print("\n====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance(balance)

        elif choice == "2":
            balance = deposit(balance)

        elif choice == "3":
            balance = withdraw(balance)

        elif choice == "4":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice! Try again.")

else:
    print("Incorrect PIN! Access Denied.")
