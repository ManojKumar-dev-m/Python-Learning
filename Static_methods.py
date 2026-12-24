""" 
Static Method = A method that belongs to the class rather than any object from the class (instance)
                Usually used for general utility functions
                
Instance Methods = Best for operations on instance of the class (objects)
Static Methods = Best for utility functions that do not need access to the class data 
"""


class Employee:
    
    def __init__(self, name, position):
        self.name = name
        self.position = position
        
    def get_info(self):
        return f"{self.name} = {self.position}"
    
    @staticmethod
    def is_valid_position(position):
        valid_position = ["Manager", "Cook", "Cashier", "Janitor", "Waiter"]
        return position in valid_position
    
    
# print(Employee.is_valid_position("Manager"))      # Static method
# print(Employee.is_valid_position("Engineer"))

employee1 = Employee("Coulson", "Manager")          # Instance Method 
employee2 = Employee("May", "Tactical")
employee3 = Employee("Fitz", "Engineer")
employee4 = Employee("Deadpool", "Cashier")

print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())
print(employee4.get_info())