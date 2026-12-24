# It shows how the 2d collections work:

# fruits = ["apple", "banana", "cherry"]
# vegetables = ["Tomato", "Potato", "Onion", "Carrot",]
# meat = ["Mutton", "Chicken", "Fish"]
#
# groceries = [fruits, vegetables, meat]

groceries = [["apple", "banana", "cherry"],
             ["Tomato", "Potato", "Onion", "Carrot",],
             ["Mutton", "Chicken", "Fish"]]

# print(groceries[0])
# print(groceries)
# print(groceries[0][0])
# print(groceries[0][1])

for grocery in groceries:
    print(grocery)
    
for grocery in groceries:
    for ingredient in grocery:
        print(ingredient)