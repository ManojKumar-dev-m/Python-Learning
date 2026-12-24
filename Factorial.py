#Program to find Factorial of a Number:

fact = 1
n = int(input("Enter a Number: "))
for i in range(1,n+1):
    fact = fact * i
print(f"Factorial of {n} is {fact}")