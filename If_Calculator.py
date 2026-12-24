# This is a Simple Calculator using If Condition

operator = input("Enter the Operator (+ - * /): ")
a = float(input("Enter the First Number: "))
b = float(input("Enter the Second Number: "))
result = 0

if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif operator == "/":
    result = a / b
else:
    print(f"The {operator} Operator is Not Supported")
print(f"The Result is {round(result, 2)}")