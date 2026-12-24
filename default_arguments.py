# default arguments - A default value for certain parameters
#                     default is used when an argument is omitted
#                     makes the functions more flexible, reduces # of arguments
#                     1. Positional, 2. Default, 3. Keyword, 4. arbitrary

# def net_price(list_price, discount = 0.0, tax = 0.05):
#     return list_price * (1 - discount) * (1 + tax)
#
# print(net_price(500))
# print(net_price(1000, 0.1))
# print(net_price(500, 0.1, 0))

import time

def count( end, start = 0):
    for i in range(start, end + 1):
        print(i)
        time.sleep(1)
    print("Done !")

count(5)