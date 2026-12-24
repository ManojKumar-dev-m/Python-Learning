# random functions and methods

import random

# print(help(random))

# result = random.randint(1, 5)

low = 1
high = 100
options = ("Rock", "Paper", "Scissors")
cards = ['A', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'J', 'Q', 'K']

# result = random.randint(low, high)
# result = random.random()
# result = random.choice(options)
random.shuffle(cards)

print(cards)

# print(result)

