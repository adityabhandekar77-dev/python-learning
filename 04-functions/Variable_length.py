def calculate(operation, *args):
    if len(args) == 0:
        return "No numbers provided"

    result = args[0]

    for n in args[1:]:
        if operation == "add":
            result += n
        elif operation == "subtract":
            result -= n
        elif operation == "multiply":
            result *= n
        elif operation == "divide":
            if n == 0:
                return "Error: Division by zero"
            result /= n
        else:
            return "Invalid operation"

    if operation not in ("add", "subtract", "multiply", "divide"):
        return "Invalid operation"

    return result

print(calculate("add", 1, 2, 3, 4))
print(calculate("subtract", 20, 5, 3))
print(calculate("multiply", 2, 3, 4))
print(calculate("divide", 100, 5, 2))
print(calculate("divide", 10, 0))
print(calculate("power", 2, 3))