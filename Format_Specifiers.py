# Format Specifiers -->     {value : flags } format a value
#                                           based on what flags are inserted
from textwrap import indent

price1 = 31231322.234
price2 = 2345.53234
price3 = -245123.324

# print(f"Price 1 is ${price1 : .2f}") //.2f means 2 decimel places with f means float
# print(f"Price 2 is ${price2 : .2f}")
# print(f"Price 3 is ${price3 : .2f}")

# print(f"Price 3 is ${price3 : 10}") --> Spaces to diaplay the value
# print(f"Price 3 is ${price3 : 10}")
# print(f"Price 3 is ${price3 : 20}")

# print(f"Price 3 is ${price3 : 010}")  --> add 0 to the empty spaces
# print(f"Price 3 is ${price3 : >10}") --> left indent
# print(f"Price 3 is ${price3 : <10}") --> right indent
# print(f"Price 3 is ${price3 : ^10}") -->center Indent

print(f"Price 2 is ${price2: }")
print(f"Price 3 is ${price3:+}")
print(f"Price 3 is ${price3:+}")
print(f"Price 3 is ${price3:,}")
print(f"Price 1 is ${price1:+,.2f}")

