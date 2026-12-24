# keyword arguments = An Argument preceded by an identifier helps with readability,
#                     order of arguments doesn't matter

# def hello(greeting, title, first_name, last_name):
#     print(f"{greeting} {title}{first_name} {last_name}")

# hello("Hello", "Mr.", "Manoj Kumar", "S")

# hello("Hello", title="Mr.", first_name="Captain", last_name="America")
# hello("Hello", title="Mr.", last_name="America", first_name="Captain")

# for x in range(1, 11):
#     print(x, end=" ")   # Then end is also an keyword Argument for the print function

# print(1,2,3,4,5,6, sep = "-") # The sep(separator) also an another keyword argument for the print function


def phone_num(name, country_code, first_five, last_five):
    return f"{name} Phone Number: +{country_code} {first_five} {last_five}"

my_phn_num = phone_num(name="Cap's", country_code=91, first_five=82481, last_five=56491)

print(my_phn_num)