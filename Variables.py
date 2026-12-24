#Variables --> Container to store a value (string, integer, float, boolean)
#   A variable behave as if it was the value it contains

first_name = "Cap"

print(first_name)

#in the above example the variable acts as the value which it contains, like

x = 10
y= x+10
print(y)

#in this example we can see that the variable acts as the value it contains.
#if the value inside the quotes like "Hello this is Cap" it is just consider as a string but print(x), the x is like the variable and not a string

print(first_name)
print("first_name")

#Format String literals is a way to use an variable or value inside a string.

print(f"Hello {first_name}")

#it is used by the syntax declaring the letter f or F before quotes and inside the quotes we can use variables or values inside the curly brackets like print(f"string{value or Variable}"

username = "ManojKumar-dev-m"
email = "manojkumar2006.dev@abc.com"

print(f"Hello {first_name}")
print(f"Your Username is : {username}")
print(f"Your Email is : {email}")

#Strings -> It is the Sequence of Characters. They can include characters, symbols, but it is treated as characters.
#It is specified by entering it in the single, double or even in triple quotes.

#Integers -> A Integer is a whole Number. Eg: 1,2,3,4,5,n....
age = 20
quantity = 6
no_of_students = 30
print(f"You are {age} years old")
print(f"You buy {quantity} of items")
print(f"You have {no_of_students} students")

#Floats --> Number with decimal points like 10.99, 6.99, etc
price = 10.99
gpa = 8.3
distance= 3.3
print(f"The price is ${price}")
print(f"Your GPA is {gpa}")
print(f"The Travel Distance is {distance}km")

#Boolean --> True / False
is_student = True
is_sale = False
is_online = True

if is_student:
    print("You are a student")
else:
    print("Not a student")


