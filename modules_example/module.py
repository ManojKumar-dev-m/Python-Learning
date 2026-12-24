# module = a file containing code i want to include in my program 
#           use "import" to include a module (built-in or own module)
#           useful to break up large code into reusable separate files


# import module_name
# import module_name as variable_name / Other_name 

# import math // import math as m

import modules_example.example as example # Example module of Math Functions

print(example.pi)
print(example.square(2))
print(example.cube(3))
print(example.circumference(3))
print(example.area(3))