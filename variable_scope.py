# variable scope = where a variable is visible and accessible
# scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in

# def func1(): 
#     # a = 1
#     x = 1             # Local Scope
#     print(x)
    
# def func2():
#     # b = 2
#     x = 2
#     print(x)
    
# func1()
# func2()


# def func1():
#     x = 1           # Enclosed Scope
#     def func2():
#         # x = 2
#         print(x)
#     func2()

# func1()


# # Global Scope
# def func1(): 
#     print(x)
    
# def func2():
#     print(x)
    
# x = 3
    
# func1()
# func2()


# Built in 
from math import e

def func1():
    print(e)

func1()