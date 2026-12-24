# File reading (.txt, .json. .csv)


# file_path = "input.txt"

# try:
#     with open(file_path, 'r') as file:
#         content = file.read()
#         print(content)
        
# except FileNotFoundError:
#     print("File not Found")
    
# except PermissionError:
#     print("Can't Open the file Permission Denied!")


# import json

# file_path = "input.json"

# try:
#     with open(file_path, 'r') as file:
#         content = json.load(file)
#         print(content)
#         print(content["name"])
        
# except FileNotFoundError:
#     print("File not Found")
    
# except PermissionError:
#     print("Can't Open the file Permission Denied!")
    
    
import csv    

file_path = "input.csv"

try:
    with open(file_path, 'r') as file:
        content = csv.reader(file)
        for row in content:
            print(row)
        
except FileNotFoundError:
    print("File not Found")
    
except PermissionError:
    print("Can't Open the file Permission Denied!")