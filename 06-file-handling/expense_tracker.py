FILENAME = "expenses.txt"

def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: ₹"))
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return amount
        except ValueError:
            print("Invalid input. Please enter a number.")

def add_expense():
    description = input("Enter description: ").strip()
    if description == "":
        print("Description cannot be empty.")
        return
    description = description.replace(",", " ")
    amount = get_amount()
    with open(FILENAME, "a") as file:
        file.write(f"{description},{amount}\n")
    print("Expense added successfully.")

def view_expenses():
    try:
        with open(FILENAME, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("No expenses found yet.")
        return

    if not lines:
        print("No expenses found yet.")
        return

    print(f"\n{'No.':<5}{'Description':<20}{'Amount':>10}")
    print("-" * 35)
    for i, line in enumerate(lines, start=1):
        try:
            description, amount = line.strip().split(",")
            print(f"{i:<5}{description:<20}{float(amount):>10.2f}")
        except ValueError:
            print(f"{i:<5}Corrupted entry skipped")

def calculate_total():
    total = 0
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                try:
                    _, amount = line.strip().split(",")
                    total += float(amount)
                except ValueError:
                    continue
    except FileNotFoundError:
        print("No expenses found yet.")
        return
    print(f"Total expenses: ₹{total:.2f}")

def main():
    while True:
        print("\n----- Expense Tracker -----")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Calculate total expenses")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            calculate_total()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()