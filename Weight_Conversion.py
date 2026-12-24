# Weight Conversion Pounds to Kg or Kg to Pounds

weight = float(input("Enter your Weight: "))
unit = input("Enter the Unit ( K / L ): ")

if unit == "K":
    weight *= 2.20462262
    unit = "Lbs"
    print(f"Your weight is {round(weight, 2)} {unit}")
elif unit == "L":
    weight /= 2.20462262
    unit = "Kbs"
    print(f"Your weight is {round(weight, 2)} {unit}")
else:
    print(f"The {unit} is not an Unit")

