def rank_students(students):
    return sorted(
        students,
        key=lambda student: (
            -student["marks"],
            student["age"],
            student["name"].lower()
        )
    )


students = [
    {"name": "Riya", "marks": 85, "age": 20},
    {"name": "aman", "marks": 92, "age": 21},
    {"name": "Zoya", "marks": 92, "age": 19},
    {"name": "Kabir", "marks": 85, "age": 20},
    {"name": "arjun", "marks": 85, "age": 20},
]

ranked = rank_students(students)

for student in ranked:
    print(student)