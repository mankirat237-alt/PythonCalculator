x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
operation = input("Choose operations (+,-,*,/,%): ")

if operation == "+":
    result = x + y
elif operation == "-":
    result = x - y
elif operation == "*":
    result = x * y
elif operation == "/":
    result  = x / y
elif operation == "%":
    result =  x % y
else:
    result = "Invalid operation"

print("Result:", result)
