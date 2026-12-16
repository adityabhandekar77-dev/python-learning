from operations import add, subtract, multiply, divide, power, modulus, floor_divide

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    while True:
        print("\n1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Modulus")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == "7":
            print("Thank you!")
            break
        if choice not in ("1", "2", "3", "4", "5", "6"):
            print("Invalid choice")
            continue
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        if choice == "1":
            print("Result:", add(a, b))
        elif choice == "2":
            print("Result:", subtract(a, b))
        elif choice == "3":
            print("Result:", multiply(a, b))
        elif choice == "4":
            print("Result:", divide(a, b))
        elif choice == "5":
            print("Result:", power(a, b))
        elif choice == "6":
            print("Result:", modulus(a, b))

if __name__ == "__main__":
    main()