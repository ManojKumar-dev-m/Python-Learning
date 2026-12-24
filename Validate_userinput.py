# Validate User Input Exercise
# username is no more than 12 characters and should be more than 3
# username must not contain spaces
# username should not contain digits

username = input("Enter your username: ")

if 3 > len(username) > 12:
    print("Your username must be between 3 and 12 characters")
elif not username.isalpha():
    print("Your username should only contain letters and whitespace and digits are not allowed")
else:
    print(f"Hello {username}, welcome to the Page!")