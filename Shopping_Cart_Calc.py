#In this exercise going to create a Shopping cart calculation

item = input("Enter the item name you want to buy: ")
price = float(input("Enter the price of the item: "))
qty = int(input("Enter the quantity of the item: "))

total = price * qty

print(f"You Ordered {qty} x {item}'s.")
print(f"The total price of the item is ₹{total}")