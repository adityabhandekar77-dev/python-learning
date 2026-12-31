print("==============Calculator============")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

addition = num1 + num2

difference = num1 - num2

mul = num1 * num2

remind = num1 % num2

power = num1 ** num2 


if num2 != 0:
    div = num1 / num2
    remind = num1 % num2
    print(f"Division: {div}")
    print(f"Remainder: {remind}")
else:
    print("Error: Cannot divide or calculate remainder by zero.")


print(f"first number:{num1}")    

print(f"Second number:{num2}")    


print(f"Addition: {addition}")

print(f"Substraction: {difference}")

print(f"Multiplication: {mul}")

print(f"remind: {remind}")

print(f"Power: {power}")





      
         
