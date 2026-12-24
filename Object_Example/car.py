class Car:
    def __init__(self, model, year, color, for_sale):  # this is a constructor, the Line is important for defining a class __ -> dunder (double under score)
    
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale
        
    # def drive(self):
    #     print("You drive the Car")
        
    # def stop(self):
    #     print("You stop the car")
        
    def drive(self):
        print(f"You drive the {self.color} {self.model}")
        
    def stop(self):
        print(f"You stop the {self.color} {self.model}")
        
    def describe(self):
        print(f"{self.year} {self.color} {self.model}")