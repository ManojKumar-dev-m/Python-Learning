# Membership Operator = used to found if a value or variable is found in a sequence
#                       (string, list, tuple, dictionary)
#                       1. in
#                       2. not in   

# word = 'APPLE'

# letter = input('Guess a Letter from a Secret Word: ').capitalize()

# if letter in word:
#     print(f"There is a {letter}")
# else:
#     print(f"{letter} is not found")
    
# if letter not in word:
#     print(f"{letter} is not found")
# else:
#     print(f"There is a {letter}")
    
    
# students = {"Cap", "Tom", "Cat", "Jerry"}

# student = input("Enter the Student Name: ")

# if student in students:
#     print(f"{student} is a Student")
# else:
#     print(f"{student} was not found")

grades = {
    "Cap" : 'C',
    "Tom" : 'A',
    "Cat" : 'B',
    "Jerry" : 'B'
}

# student = input("Enter the Student Name: ")

# if student in grades:
#     print(f"{student}'s grade is {grades[student]}")
# else:
#     print(f"{student} was not found")

email = input("Enter an email: ")

if '@' in email and '.' in email:
    print("Valid Email")
else:
    print("Invalid Email")