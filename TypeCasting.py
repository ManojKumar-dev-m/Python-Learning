#TypeCasting --> the process of converting a variable from one data type to other
#   str(), int(), float(), bool()
# type() function is used to see the datatype of a variable

name = "Cap"
age = 20
gpa = 8.3
is_student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))


# age = float(age)
gpa = int(gpa)
is_student = str(is_student)

age = str(age)
age += "1"

print(age,"\n", gpa,"\n",  is_student,"\n", age)

print(type(age))

name = bool(name)

print(name)
name = ""
name = bool(name)
print(name)

#An empty string is considered as false and a string is considered as a true