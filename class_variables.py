# class variables = Shared among all instance of a class
#                   Defined outside the constructor
#                   Allow me to share data among all object created from the class


class Student:
    
    department = "Computer Science"
    no_of_students = 0
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.no_of_students += 1
        
student1 = Student("Manoj Kumar", 20)
student2 = Student("Imran", 19)
student3 = Student("Naveen", 19)

# print(f"Name: {student1.name}, Age: {student1.age}, Department: {student1.department}")
# print(f"Name: {student2.name}, Age: {student2.age}, Department: {student2.department}")

# print(f"Name: {student1.name}, Age: {student1.age}, Department: {Student.department}")  # Class Variable can be accessed directly by the Class name not need of the object name
# print(f"Name: {student2.name}, Age: {student2.age}, Department: {Student.department}")


# print(Student.no_of_students)

print(f"{Student.department} Department has {Student.no_of_students} students" )
print()
print(student1.name)
print(student2.name)
print(student3.name)