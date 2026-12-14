students = [
    ["Alex", 85, 90],
    ["Sam", 72, 80],
    ["John", 95, 88]
]



highest_avg = 0
top_student = ""

for student in students:
    name = student[0]
    marks = student[1:]
    average = sum(marks) /len(marks)
    print(f"{name}'s average: {average:.2f}")

if average > highest_avg:
        highest_avg = average
        top_student = name

print(f"Top student: {top_student}")
print(f"Average: {highest_avg:.2f}")

