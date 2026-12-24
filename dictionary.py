#dictionary = a collection of {key: Value} pairs.
#           --> Ordered and Changeable. No Duplicates

capitals = {
    "USA" : "Washington D.C.",
    "India": "New Delhi",
    "Russia": "Moscow",
    "China": "Beijing"
}

#print(capitals)
#print(dir(capitals))
#print(help(capitals))

# print(capitals.get("USA")) # returns Washington D.C.
# print(capitals.get("Japan")) # returns None
#
# if capitals.get("US"):
#     print("The Capital Exist")
# else:
#     print("The Capital Not Exist")
#
# capitals.update({"Germany" : "Berlin"}) # Adds a New_pair
# capitals.update({"USA" : "New York"}) # Updates an existing pair

# capitals.pop("USA") # Delete the Pair Respect to it
# capitals.popitem() # Delete the Latest Pair in the Dict
# capitals.clear() #Clears the Whole Dict

# keys = capitals.keys()
#
# for key in keys:
#     print(key)

# values = capitals.values()
#
# for value in values:
#     print(value)

for key, value in capitals.items():
    print(f"{key}: {value}")
