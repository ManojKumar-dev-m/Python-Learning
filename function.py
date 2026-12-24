# function - A Block of reusable code
#   place () after function name to invoke it


# def hello_world():
#     print("Hello world !")
#
# hello_world()
# hello_world()
# hello_world()

# def welcome(name):
# #     print(f"Welcome {name}!")
# #
# # welcome("Cap")
# # welcome("Tom")
# # welcome("Abisha")

# def birthday(name, age):
#     print(f"Happy Birthday {name}")
#     print(f"You are {age} years old")
#     print()
#
# birthday("Cap", 18)
# birthday("James", 18)

def display_invoice(name, amount, due_date):
    print(f"Hello {name}")
    print(f"Your bill of ${amount:.2f} is due: {due_date}")
    print()

display_invoice("Cap", 30, "12-12-2026")
display_invoice("Tom", 3120, "12-09-2026")
