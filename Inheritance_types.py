# multiple inheritance = inherit from more than one parent class
#                        C(A, B)
# 
# multilevel inheritance = inherit from a parent which inherits from another parent
#                           C(B) <- B(A) <- A

class Animal:
    def __init__(self, name):
            self.name = name
    
    def sleep(self):
        print(f"The {self.name} is Sleeping")
        
    def eat(self):
        print(f"The {self.name} is Eating")

class Prey(Animal):
    def flee(self):
        print(f"The {self.name} is fleeing")

class Predator(Animal):
    def hunt(self):
        print(f"The {self.name} is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass


rabbit = Rabbit("Mikie")
hawk = Hawk("Garudan")
fish = Fish("Beta")

rabbit.flee()
# rabbit.hunt()  # AttributeError: 'Rabbit' object has no attribute 'hunt'

# Hawk.flee()  # AttributeError: type object 'Hawk' has no attribute 'flee'
hawk.hunt()

fish.flee()
fish.hunt()

rabbit.eat()
fish.sleep()