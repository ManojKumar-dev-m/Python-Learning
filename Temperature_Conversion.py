# Temperature Conversion

unit = input("Temperature in Celsius or Fahrenheit (C / F): ")
value = float(input("Enter the Temperature Value: "))

if unit == "C":
    value = value * (9/5) + 32
    print(f"The Temperature Value is {round(value, 1)}°F")
elif unit == "F":
    value = (value - 32) * (5/9)
    print(f"The Temperature Value is {round(value, 1)}°C")
else:
    print(f"The {unit} is a NOT Supported Unit")
