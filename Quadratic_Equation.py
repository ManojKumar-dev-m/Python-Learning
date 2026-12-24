# Program to find the roots of the Quadratic Equation
# Basic Formula = -b+sqrt(b*b - 4ac) / 2a
import math

a = int(input("Enter the Coefficient A: "))
b = int(input("Enter the Coefficient B: "))
c = int(input("Enter the Coefficient C: "))

d = b * b - 4 * a * c

if d == 0:
    x = -b / (2 * a)
    print(f"\nThe Root is {round(x, 2)}")
elif d > 0:
    x = (-b + math.sqrt(d)) / (2 * a)
    y = (-b - math.sqrt(d)) / (2 * a)
    print(f"\nThe Roots are  {round(x, 2)}, {round(y, 2)}")
else:
    real = -b/(2*a)
    imag = math.sqrt(-d) / (2*a)
    print(f"\nThe Roots are {round(real, 2)} + {round(imag, 2)}i, {round(real, 2)} - {round(imag, 2)}i")