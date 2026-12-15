students = {
    "S101": {"name": "Alex", "marks": 85},
    "S102": {"name": "Sam", "marks": 72},
    "S103": {"name": "John", "marks": 93},
    "S104": {"name": "David", "marks": 64}
}

print("All students:")
for sid, info in students.items():
    print(sid, info["name"], info["marks"])

students["S105"] = {"name": "Kevin", "marks": 88}

students["S102"]["marks"] = 80

total = 0
for info in students.values():
    total += info["marks"]
average = total / len(students)
print("\nAverage marks:", average)

top_id = None
top_marks = 0
for sid, info in students.items():
    if info["marks"] > top_marks:
        top_marks = info["marks"]
        top_id = sid
print("\nTopper:", top_id, students[top_id]["name"], top_marks)

print("\nStudents with 75 or above:")
for sid, info in students.items():
    if info["marks"] >= 75:
        print(sid, info["name"], info["marks"])

record = students.get("S103")
print("\nSearch result for S103:", record)