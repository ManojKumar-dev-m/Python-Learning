from car import Car

car1 = Car("BMW M3 GTR", 2005, "White and Blue", True)
car2 = Car("Mustang", "2024", "Black", "False")

# print(car1) # Output = <__main__.Car object at 0x0000017D0EACD220> # It is the Location of the Object

# print(car1.model)   #BMW M3 GTR
# print(car1.year)    
# print(car1.color)
# print(car1.for_sale)

# print(car2.model)   #Mustang
# print(car2.year)    
# print(car2.color)
# print(car2.for_sale)

car1.drive()
car2.stop()

car1.describe()
car2.describe()