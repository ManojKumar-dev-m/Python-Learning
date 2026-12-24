# To Calculate the Hypotenuse of the Triangle

import math

a = float(input("Enter the Length of Side a: "))
b = float(input("Enter the Length of Side b: "))

hypotenuse = math.sqrt(pow(a, 2) + pow(b, 2))

print(f"Hypotenuse of the Triangle is {hypotenuse}cm")