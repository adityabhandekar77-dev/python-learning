password = input("Enter Password: ")


condition1 = any(char.isdigit() for char in password)
condition2 = any(char.islower() for char in password)
condition3 = any(char.isupper() for char in password)

condition4 = any(not char.isalnum() and not char.isspace() for char in password)


condition5 = len(password) >= 8

score = sum([
    condition1,
    condition2,
    condition3,
    condition4,
    condition5
])

if score == 5:
    print("Strong")
elif score >= 3:
    print("Medium")
else:
    print("Weak")