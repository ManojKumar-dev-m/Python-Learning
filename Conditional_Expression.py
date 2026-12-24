# Conditional Expression --> A one Line Conditional Statment (Ternary Operation)
# x if condition else y
# If condition is true it execute X or else it execute Y

# age = 18
#
# print("Can Watch A Rated Movies" if age >= 18 else "Cannot Watch A Rated Movies")

# num = 3
# result = "Even Number" if num % 2 == 0 else "Odd Number"
# print(result)

a = 312
b = 12

max_num = a if a > b else b
min_num = a if a < b else b
print(f"Highest number is {max_num}")
print(f"Lowest number is {min_num}")