# Magic methods = Dunder methods (double underscore) __init__, __str__, __eq__ 
#                 They are automatically called by many of python's built in operations.
#                 They allow developers to define or customize the behavior of the objects

class Book:
    
    # Constructor
    def __init__(self, title, author, no_of_pages):
        self.title = title
        self.author = author
        self.no_of_pages = no_of_pages
        
    # String Method     
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    
    # Equal Method
    def __eq__(self, value):
        return self.title == value.title and self.author == value.author
    
    # Less than Method
    def __lt__(self, other):
        return self.no_of_pages < other.no_of_pages
    
    # greater than Method
    def __gt__(self, other):
        return self.no_of_pages > other.no_of_pages
    
    # add method
    def __add__(self, other):
        return f"{self.no_of_pages + other.no_of_pages} pages"
    
    # contain method
    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author
    
    # getitem method
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "no_of_pages":
            return self.no_of_pages 
        else:
            return f"The key '{key}' was not found" 
        
book1 = Book("The Chronicles of Narnia", "C.S. Lewis", 240)
book2 = Book("Lord of the Rings", "J.R.R. Tolkien", 234)
book3 = Book("Harry Potter", "J.K. Rowling", 340)
book4 = Book("Harry Potter", "J.K. Rowling", 340)

# print(book1)        # Returns the Address of the object     # By the __str__ it can be changed
# print(book2)
# print(book3)

# print(book3 == book4)       # It will automatically triggers the __eq__ method
# print(book1 < book3)        # __lt__ method
# print(book2 > book1)        # __gt__ method
# print(book4 + book1)        # __add__ method
# print("Rings" in book2)     # __contains__ method

print(book2["title"])         # __getitem__ method
print(book1["title"])
print(book3["title"])

print(book1["author"])
print(book2["author"])
print(book3["author"])

print(book1["no_of_pages"])
print(book2["no_of_pages"])
print(book3["no_of_pages"])

print(book3["abc"])
