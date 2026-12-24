# Arbitrary Arguments

# *args = allows me to pass multiple non-key arguments
# **kwargs = allows me to pass multiple keyword arguments

# * - Unpacking Operator

# def add(a, b):
#     return a + b

# print(add(1, 2))

# def add(*args):
#     total = 0
#     for arg in args:
#         total += arg
#     return total

# def add(*num):
#     total = 0
#     for n in num:
#         total += n
#     return total

# print(add(1,2,3,4,5,6))
# print(add(1,2,3,4))

# def display_name(*names):
#     for name in names:
#         print(name, end=" ")
        
# display_name("Mr.", "Manoj", "Kumar", "S",)
# print()
# display_name("Mr.", "Aegon", "Targeryan", "III", "John", "Snow")


# def disp_address(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key:15}: {value}")

# disp_address(
#     door_no = 205,
#     street = "ITI Colony",
#     city = "Aathikulam",
#     post_office = "K. Pudur",
#     District = "Madurai",
#     pin_code = 625007,
#     state = "TamilNadu",
#     country = "India"
# )


def shopping_label(*args, **kwargs):
    for arg in args:
        print(arg, end = ' ')
    print()
    
    if 'door_no' in kwargs:
        print(f"{kwargs.get('door_no')}, {kwargs.get('street')} ")
    else:
        print(f"{kwargs.get('street')} ")
    print(f"{kwargs.get('town')}, {kwargs.get('city')} - {kwargs.get('zip')}")

shopping_label(
    "Mr.", "Manoj", "Kumar", "S",
    door_no = 205,
    street = "ITI Colony.",
    town = "Aathikulam",
    city = "Madurai",
    zip = 625007
)

print()

shopping_label(
    "Mr.", "Captain", "America",
    # door_no = 205,
    street = "123 fake st.",
    town = "Brooklyn",
    city = "USA",
    zip = 54321
)

