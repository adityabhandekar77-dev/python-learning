import json

FILENAME = "expenses.json"

def load_expenses():
    try:
        with open(FILENAME, "r") as file:
            data = json.load(file)
        if not isinstance(data, list):
            print("Data file is corrupted. Starting with an empty list.")
            return []
        return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Data file is corrupted. Starting with an empty list.")
        return []

def save_expenses(expenses):
    with open(FILENAME, "w") as file:
        json.dump(expenses, file, indent=4)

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

def add_expense(expenses):
    description = input("Enter description: ").strip()
    if description == "":
        print("Description cannot be empty.")
        return
    amount = get_amount()
    expenses.append({"description": description, "amount": amount})
    save_expenses(expenses)
    print("Expense added successfully.")

def view_expenses(expenses):
    if not expenses:
        print("No expenses found yet.")
        return
    print(f"\n{'No.':<5}{'Description':<20}{'Amount':>10}")
    print("-" * 35)
    for i, expense in enumerate(expenses, start=1):
        try:
            print(f"{i:<5}{expense['description']:<20}{expense['amount']:>10.2f}")
        except (KeyError, TypeError, ValueError):
            print(f"{i:<5}Corrupted entry skipped")

def calculate_total(expenses):
    total = 0
    for expense in expenses:
        try:
            total += float(expense["amount"])
        except (KeyError, TypeError, ValueError):
            continue
    print(f"Total expenses: ₹{total:.2f}")

def main():
    expenses = load_expenses()
    while True:
        print("\n----- Expense Tracker -----")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Calculate total expenses")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            calculate_total(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()