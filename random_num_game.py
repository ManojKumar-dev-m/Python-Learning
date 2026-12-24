# Number Guessing Game
# Example program for Understanding the random module

import random

lowest_num = 0
highest_num = 100

answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True

print('Python Number Guessing Game')
print(f'Select a Number Between {lowest_num} and {highest_num}')

while is_running:
    guess = input("Enter your guess: ")
    guesses += 1

    if guess.isdigit():
        guess = int(guess)
        if guess < lowest_num or guess > highest_num:
            print("The Number is Out of Range")
            print(f"Please Select a Number Between {lowest_num} and {highest_num}")
        elif guess > answer:
            print("Too High! Try Again")
        elif guess < answer:
            print("Too Low! Try Again")
        else:
            print("\nYou Won!")
            print(f'The Answer is: {answer}')
            print(f'You guessed after {guesses} guesses')
            is_running = False
    else:
        print('Invalid Input')
        print(f"Please Select a Number Between {lowest_num} and {highest_num}")



