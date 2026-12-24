# Inheritance = Allows a class to inherit  attributes and methods from another class
#               Helps with code reusability and extensibility
#               class child(parent)


class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
        
    def sleep(self):
        print(f"{self.name} is Sleeping")
        
    def eat(self):
        print(f"{self.name} is Eating")
        
class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

class Mouse(Animal):
    def speak(self):
        print("Squeez!")

dog = Dog("Scooby")
cat = Cat("Tom")
mouse = Mouse("Jerry")

print(dog.name)
dog.sleep()

cat.eat()

print(cat.is_alive)

dog.speak()
cat.speak()