# Indexing --> accessing elements of a sequence using [] (indexing Operator)
# [start : end : step]

debit_card_number = "1234-5678-1234-5678"

# print(debit_card_number[0]) --> Index value start at 0
# print(debit_card_number[2]) --> Accessing the Index Value
# print(debit_card_number[1:3])
# print(debit_card_number[:4]) ->> second is the end value,
# unlike starting value is  inclusive ending value is exclusive

# print(debit_card_number[::2])
# print(debit_card_number[0:4:2]) --> It is like a iteration skips the number we give

# last_digits = debit_card_number[-4:]
# print(f"XXXX-XXXX-XXXX-{last_digits}")

# reverse = debit_card_number[::-1] --> the Step Value of -1 gives revere the string
# print(reverse)