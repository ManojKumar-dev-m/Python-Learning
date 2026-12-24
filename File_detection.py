# Python file detection

import os           # os module to connect with python 

# file_path = "test.txt"
# file_path = "C:/Users/Cap/PycharmProjects/PythonProject/test.txt"
file_path = "/"

# Relative file path --> "test.txt", "folder/test.txt"
# Absolute file path -->  ""C:/Users/Cap/PycharmProjects/PythonProject/test.txt""  \ - > escape character so use \\ or /

if os.path.exists(file_path):
    print(f"The location '{file_path}' exists")
    
    if os.path.isfile(file_path):
        print("It is a file")
    elif os.path.isdir(file_path):
        print("It is a Directory")
else:
    print("The location does not exist !")