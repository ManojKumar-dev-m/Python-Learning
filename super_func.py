# super() = Functions used in child class to call new methods from a parent class (superclass)
#           Allows you to extend the functionality of the inherited class

# class Circle:
#     def __init__(self, color, filled, radius):
#         self.color = color
#         self.filled = filled
#         self.radius = radius
        
# class Square:
#     def __init__(self, color, filled, width):
#         self.color = color
#         self.filled = filled
#         self.width = width
        
# class Triangle:
#     def __init__(self, color, filled, width, height):
#         self.color = color
#         self.filled = filled
#         self.width = width
#         self.height = height
        

class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled   
        
    def describe(self):
        print(f"It is {self.color} and {"filled" if self.is_filled else "not filled"}")     

class Circle(Shape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color, is_filled) 
        self.radius = radius
        
    def describe(self):
        print(f"It is a Circle with the area of {3.14 * self.radius * self.radius}Cm^2")
        super().describe()
        
class Square(Shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width
    
    def describe(self):
        print(f"It is a Square with the area of {self.width ** 2}Cm^2")
        super().describe()
        
class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height
    
    def describe(self):
        print(f"It is a Triangle with the area of {self.width *  self.height / 2}Cm^2")
        super().describe()        
        
circle = Circle("Red", True, 5.5)
triangle = Triangle("Green", False, 5.5, 6.7)
square = Square("Blue", True, 5.5)

# print(f"Circle Color: {circle.color}, Is_filled: {circle.is_filled}, Radius: {circle.radius}Cm")
# print(f"Square Color: {square.color}, Is_filled: {square.is_filled}, Width: {square.width}Cm")
# print(f"Triangle Color: {triangle.color}, Is_filled: {triangle.is_filled}, Width: {triangle.width}Cm, Height: {triangle.height}Cm")
        
        
circle.describe()
triangle.describe()
square.describe()