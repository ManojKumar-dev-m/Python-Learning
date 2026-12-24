# Object = A "Bundle" of related attributes (variables) and methods (functions)
#          Ex. Table, Mouse, Book, etc...
#          I need a class to create many objects.

# Class = (blueprint) used to design the structure and layout of an object

class Car:
    def __init__(self, model, year, color, for_sale):  # this is a constructor, the Line is important for defining a class __ -> dunder (double under score)
    
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale
        
car1 = Car("BMW M3 GTR", 2005, "White and Blue", True)
car2 = Car("Mustang", "2024", "Black", "False")

print(car1) # Output = <__main__.Car object at 0x0000017D0EACD220> # It is the Location of the Object

print(car1.model)   #BMW M3 GTR
print(car1.year)    
print(car1.color)
print(car1.for_sale)

print(car2.model)   #Mustang
print(car2.year)    
print(car2.color)
print(car2.for_sale)
        