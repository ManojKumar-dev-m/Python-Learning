# List Comprehension = A Concise way to create lists in python
#                       compact and easier to read than traditional loops
#                       [expression for value in iterable if condition]

# doubles = []

# for x in range(1, 11):
#     doubles.append(x * 2)
    
# print(doubles)

# doubles = [x * 2 for x in range(1, 11)]
# triples = [y * 3 for y in range(1, 11)]
# squares = [z * z for z in range(1, 11)]
# print(doubles)
# print(triples)
# print(squares)

fruits = ["apple", "banana", "orange", "peach"]

# fruits = [fruit.upper() for fruit in fruits]
# print(fruits)

# fruits = [fruit.upper() for fruit in ["apple", "banana", "orange", "peach"]]
# print(fruits)

# fruits_chars = [fruit[0] for fruit in fruits]
# print(fruits_chars)

# nums = [1, -2, 3, 4, -5, 6, -7]

# positive_nums = [num for num in nums if num >=0]
# negative_nums = [num for num in nums if num < 0]
# even_nums = [num for num in nums if num % 2 == 0]
# odd_nums = [num for num in nums if num % 2 != 0]


# print(positive_nums)
# print(negative_nums)
# print(even_nums)
# print(odd_nums)


grades = [12, 45, 67, 87, 45, 69, 80, 95]

passing_grades = [grade for grade in grades if grade >= 50]

print(passing_grades)
