username = input("Enter your full name: ").strip()

parts = username.split()

first_name = parts[0]
last_name = parts[-1]

initials = (first_name[0] + last_name[0]).upper()

first_3 = first_name[:3]
last_3 = last_name[-3:]

generated_username = f"{first_name}_{last_name}".lower()

print(f"First Name: {first_name}")
print(f"Last Name: {last_name}")
print(f"Initials: {initials}")
print(f"Username: {generated_username}")
print(f"First 3 characters: {first_3}")
print(f"Last 3 characters: {last_3}")
