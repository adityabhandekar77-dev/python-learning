students = [
    ("Alex", 85, 90),
    ("Sam", 72, 80),
    ("John", 95, 88),
    ("David", 60, 75)
]

averages = {}
count_above_80 = 0

print(f"{'Name':<10}{'Mark 1':<10}{'Mark 2':<10}{'Average':<10}")
print("-" * 40)

for name, m1, m2 in students:
    avg = (m1 + m2) / 2
    averages[name] = avg
    print(f"{name:<10}{m1:<10}{m2:<10}{avg:<10.2f}")
    if m1 > 80:
        count_above_80 += 1

top_student = max(averages, key=averages.get)

print()
print(f"Highest average: {top_student} ({averages[top_student]:.2f})")
print(f"Students scoring above 80 in first subject: {count_above_80}")