# exception = An event that interrupts the flow of a program
#             (ZeroDivisionError, TypeError, ValueError)
#             1. try, 2. except, 3. finally

# 1 / 0         # ZeroDivisionError: division by zero
# 1 + "1"       # TypeError: unsupported operand type(s) for +: 'int' and 'str'
# int("pizza")  # ValueError: invalid literal for int() with base 10: 'pizza' 

try:
    number = int(input("Enter a Number: "))
    print(1 / number)
except ZeroDivisionError:
    print("You can't divide a number with Zero Fool!")
except ValueError:
    print("Enter only number please")
except Exception:
    print("Something went wrong")
finally:
    print("Do some cleanup here")


# It can handle all exceptions but not know the cause
# except Exception:                   
#     print("Something went wrong")

