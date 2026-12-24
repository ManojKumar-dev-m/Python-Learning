# Rock Paper Scissor Game
# It is an Example Program to understand random function

import random

options = ["Rock", "Paper", "Scissor"]

running = True

print("Rock Paper Scissor Game")

while running:

    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("\nEnter your choice (Rock, Paper, Scissor): ").capitalize()

    print(f"\nPlayer chose: {player}")
    print(f"Computer chose: {computer}")

    if player == computer:
        print("Draw")
    elif (player == "Rock" and computer == "Paper") or (player == "Paper" and computer == "Scissor") or (
            player == "Scissor" and computer == "Rock"):
        print("Computer win!")
    else:
        print("Player wins!")

    if not input("\nDo you want to play again? (y/n): ").lower() == "y":
        running = False

print("\nThank you for playing!")

