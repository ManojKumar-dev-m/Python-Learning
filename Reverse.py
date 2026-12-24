#Program to Return reverse a Number

digit = 0
reverse = 0
n = int(input("Enter a Number: "))
# for i in range(1,n>0):
#     digit = n % 10
#     reverse = reverse * 10 + digit
#     n = n // 10
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10
print(f"Reversed Number: {reverse}")