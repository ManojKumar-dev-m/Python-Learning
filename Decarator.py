# Decorator = A function that extend the behavior of another function
#             w/o modifying the base function 
#             pass the base function as an argument to the decorator

#           @add_sprinklers
#           get_ice_cream("Vanilla")

def add_sprinklers(func):
    def wrapper(*args, **kwargs):
        print("*** You add Sprinkles ✨ ***")
        func(*args, **kwargs)
    return wrapper

def add_fudge(func):
    def wrapper(*args, **kwargs):
        print("** You add Fudge 🍫 **")
        func(*args, **kwargs)
    return wrapper

@add_sprinklers
@add_fudge
def get_ice_cream(flavor):
    print(f"Here is your {flavor} ice cream 🍧")
    
get_ice_cream("Vanilla")