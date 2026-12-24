# Iterables = An Object / Collection that can return its element one at a time ,
#               Allowing it to be iterated over a loop. 

# numbers = [1, 2, 3, 4, 5]
# numbers = (1, 2, 3, 4, 5)

# fruits = {"Apple", "Orange", "Banana", "Grapes"}

# name = "Captain America"

my_dict = {
    'A' : 1,
    'B' : 2,
    'C' : 3
}

# for number in numbers:  # Name should be descriptive.
#     print(number)

# for number in reversed(numbers):
#     print(number, end=" - ")

# for number in numbers:
#     print(number)

# for fruit in fruits:
#     print(fruit)

# for character in name:
#     print(character, end="")
    
for key in my_dict:
    print(key)
print()
for value in my_dict.values():
    print(value)
print()
for item in my_dict.items():
    print(item)
print()
for key, value in my_dict.items():
    print(f"{key} = {value}")