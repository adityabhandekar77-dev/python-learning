balance = 0

def deposit(amount):
    global balance
    if amount <= 0:
        print("Invalid deposit amount")
        return
    balance += amount
    print(f"Deposited: {amount}")

def withdraw(amount):
    global balance
    if amount <= 0:
        print("Invalid withdrawal amount")
    elif amount > balance:
        print("Insufficient balance")
    else:
        balance -= amount
        print(f"Withdrawn: {amount}")

def check_balance():
    print(f"Current balance: {balance}")

def main():
    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            deposit(amount)
        elif choice == "2":
            amount = float(input("Enter amount: "))
            withdraw(amount)
        elif choice == "3":
            check_balance()
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice")

main()