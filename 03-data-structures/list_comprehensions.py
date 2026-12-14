numbers = [12, 45, 67, 22, 89, 34, 90, 51, 18, 73]


squares = [number **2 for number in numbers]
print(squares)
print()

evens = [n for n in numbers if n % 2 == 0]
print(evens)
print()

num50 = [n for n in numbers if n > 50]
print(num50)
print()


status = ["Pass" if n >= 40 else "Fail" for n in numbers]
print(status)