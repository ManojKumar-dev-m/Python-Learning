# Logical Operators ==> And, Or, Not
#
# And --> if all condition is True then True else False
# Or --> if any one Condition is True then True else False
# Not --> Opposite to the Condition (True --> False || False --> True)

# age = 18
# certificate  = "A"
#
# if age >= 18 and certificate == "A":
#     print("You are allowed to Watch A Certified Movie")
# elif age < 12 and age > 3 and certificate == "U":
#     print("You are allowed to Watch the U Certified Movie")
# elif age >= 12 and certificate == "UA" or certificate == "U":
#     print("You are allowed to Watch the UA / U Certified Movie")
# else:
#     print("You are Not allowed to Watch the Movie")

temp = 28
is_Sunny = False

if temp >= 28 and is_Sunny:
    print("It is Hot Outside 🥵")
    print("It is Sunny ☀️")
elif temp < 0 and is_Sunny:
    print("It is Cold Outside 🥶")
    print("It is Sunny ☀️")
elif 28 > temp > 0 and is_Sunny:
    print("It is Warm Outside 😎")
    print("It is Sunny ☀️")
elif temp >= 28 and not is_Sunny:
    print("It is Hot Outside 🥵")
    print("It is Cloudy 🌤️️")
elif temp < 0 and not is_Sunny:
    print("It is Cold Outside 🥶")
    print("It is Cloudy 🌨️️")
elif 28 > temp > 0 and not is_Sunny:
    print("It is Warm Outside 😎")
    print("It is Cloudy 🌥️")
