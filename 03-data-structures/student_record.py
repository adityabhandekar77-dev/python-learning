names = ["Alex", "Sam", "John", "David"]
marks = [85, 42, 91, 67]

average = sum(marks) / len(marks)

print(f"Class Average: {average:.2f}")
print()

for serial, (name, mark) in enumerate(zip(names, marks), start=1):

    if mark >= 90:
        grade = "A"
    elif mark >= 80:
        grade = "B"
    elif mark >= 70:
        grade = "C"
    elif mark >= 60:
        grade = "D"
    else:
        grade = "F"

    status = "Pass" if mark >= 40 else "Fail"

    print(f"{serial}. {name}: {mark} | Grade: {grade} | {status}")