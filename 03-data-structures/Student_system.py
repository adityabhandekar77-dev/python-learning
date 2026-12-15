import copy

students = [
    ["Alex", [85, 90, 78]],
    ["Sam", [72, 80, 88]],
    ["John", [95, 88, 92]]
]


shallow = copy.copy(students)


deep = copy.deepcopy(students)


shallow[0][0] = 100

deep[1][0] = 100


print(students)
print(deep)
print(shallow)