# return - Statement used to end a function
#               and send the result back to caller

# Statement used to end a function and return a value

# def add(x, y):
#     return x + y
#
# def subtract(x, y):
#     return x - y
#
# def multiply(x, y):
#     return x * y
#
# def divide(x, y):
#     return x / y
#
# print(add(1, 2))
# print(subtract(1, 2))
# print(multiply(1, 2))
# print(divide(1, 2))

def full_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return f"{first} {last}"

print(full_name("cap", "edits"))