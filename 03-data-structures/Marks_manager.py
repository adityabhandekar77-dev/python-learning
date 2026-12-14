marks = [78, 92, 45, 88, 67, 92]

marks.append(56)
marks.remove(88)


marks.sort(reverse=True)
print(marks)

print("Highest marks:", max(marks))
print("Lowest marks:", min(marks))

average = sum(marks) / len(marks)
print(f"Marks Average: {average}")

print("Students with 92:", marks.count(92))
