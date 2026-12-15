python_students = {"Alex", "Sam", "John", "David", "Mike"}
java_students = {"Sam", "John", "Peter", "Mike", "Chris"}

unique = python_students | java_students
common = python_students & java_students
pythonS = python_students - java_students
either = python_students ^ java_students

python_students.add("Kevin")


print("All students:", unique)
print("Common students:", common)
print("Python only:", pythonS)
print("Only one course:", either)
print("Is David in Java?", "David" in java_students)