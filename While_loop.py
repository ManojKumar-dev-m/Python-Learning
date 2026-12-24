# while Loop --> execute some code while some condition remains true

# name = input("Enter your name: ")
#
# while name == "":
#     print("You not entered your name!")
#     name = input("Enter your name: ")
# print(f"Hello {name}")

# age = int(input("Enter your age: "))
#
# while age < 0:
#     print("Age can't be negative")
#     age = int(input("Enter your age: "))
# print(f"Your are {age} years old")

# food = input("Enter your Favourite Food (q to quit): ")
#
# while not food == 'q':
#     print("Your favourite food is " + food)
#     food = input("Enter your favourite Food (q to quit): ")
# print("Bye")


num = int(input("Enter a number between 1 - 10: "))

while num < 1 or num > 10:
    print(f"{num} is not between 1 and 10")
    num = int(input("Enter a number between 1 - 10: "))
print(f"Entered Number is {num}")