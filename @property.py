# @property = Decorator used to define a method as a property (it can be accessed like an attribute)
#             Benefit: Add additional logic when read, write, or delete attributes
#             Gives you getter, setter, and delete method


class Rectangle:
    def __init__(self, width, height):
        self._width = width                     # _name = Protected Variable
        self._height = height
        
    @property
    def width(self):
        return f"{self._width:.1f}cm"
    
    @property
    def height(self):
        return f"{self._height:.1f}cm"
    
    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater than zero") 
        
    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("Height must be greater than zero") 
            
    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")
        
    @height.deleter
    def height(self):
        del self._height
        print("height has been deleted")
        
    
rectangle = Rectangle(4, 5)
# rectangle2 = Rectangle(0, 0)

rectangle.width = 0
rectangle.width = 13

rectangle.height = 0
rectangle.height = 45


# print(rectangle._width)
# print(rectangle._height)

""" print(rectangle.width)
print(rectangle.height) """

print(rectangle.width)
print(rectangle.height)

del rectangle.width
del rectangle.height


# print(rectangle2._width)
# print(rectangle2._height)

