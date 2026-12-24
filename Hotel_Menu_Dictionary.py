# Hotel Menu Program.
# This is an Example Program for Dictionary which consist of hotel menu.

menu = {
    "Parotta" : 20.00,
    "Egg Parotta" : 80.00,
    "Chicken Rice" : 100.00,
    "Chicken Noodles" : 100.00,
    "Chilli Parotta" : 80.00,
    "Chicken Biryani" : 140.00,
    "Mutton Biryani" : 170.00,
    "Plain Biryani" : 50.00,
    "Plain Biryani with Egg" : 60.00
}

cart = []
total = 0

print("--------------- MENU ---------------")
for key, value in menu.items():
    print(f"{key:25}: ₹{value:.2f}")

print("-------------------------------------")

while True:
    food = input("Enter the Item (q to quit): ")

    if food == "q" or food == "Q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

print()
print("--------------- ORDER ---------------")
for item in cart:
    for key, value in menu.items():
        if item == key:
            print(f"{key:25}: ₹{value:.2f}")
    total += menu.get(item)
print("- - - - - - - - - - - - - - - - - - -")
print(f"{'Total':25}: ₹{total:.2f}")
print("- - - - - - - - - - - - - - - - - - -")