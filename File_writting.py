# Python Writing files (.txt, .json, .csv)

# Mode types
# w = write
# r = read
# x = write only if the file not exist
# a = append

# txt_data = "I Like Parotta with Veg Gravy!"
# file_path = "output.txt"

# try:
#     with open(file = file_path, mode = "a") as file:
#         file.write(txt_data + "\n")
#         print(f"txt file '{file_path} was created")    
# except FileExistsError:
#     print("That File Already Exists!")




# characters = ["Iron Man", "Captain America", "Hulk", "Thor"]
# file_path = "output.txt"

# try:
#     with open(file = file_path, mode = "a") as file:
#         for character in characters:
#             file.write(character + "\n")
#         print(f"txt file '{file_path} was created")    
# except FileExistsError:
#     print("That File Already Exists!")



# import json

# file_path = "output.json"

# student = {
#     "name" : "Cap",
#     "roll" : "26MCA014",
#     "age" : 20
# }

# with open(file_path, 'w') as file:
#     json.dump(student, file, indent = 4)            #dump() method is used to convert the dictionary to the json string
#     print(f"json file '{file_path} was created")
    
    
    
import csv

file_path = "output.csv"
students = [
    ["Name", "Roll No", "Age"],
    ["Imran", "26MCA014", 20], 
    ["Manoj", "26MCA012", 23],
    ["Naveen", "26MCA023", 21]
]

with open(file_path, 'w', newline = '') as file:
    writer = csv.writer(file)                       # writer -- it is an object
    for row in students:
        writer.writerow(row)
    print(f"csv file '{file_path}' was created")