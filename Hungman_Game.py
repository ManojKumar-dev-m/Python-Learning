# HungMan Game using Python

from wordslist import words
import random


# for word in words:
#     uppercase_words.append(word.upper())



# print(uppercase_words)

# Dictionary for ASCII Art - Key : ()
hangman_art = {
    0: (
        "     ",
        "     ",
        "     "
    ),
    1: (
        "  o  ",
        "     ",
        "     "
    ),
    2: (
        "  o  ",
        "  |  ",
        "     "
    ),
    3: (
        "  o  ",
        " /|  ",
        "     "
    ),
    4: (
        "  o  ",
        " /|\\",
        "     "
    ),
    5: (
        "  o  ",
        " /|\\",
        " /   "
    ),
    6: (
        "  o  ",
        " /|\\",
        " / \\"
    )
}

# for line in hangman_art[2]:
#     print(line)

def display_men(wrong_answers):
    print("-----")
    for line in hangman_art[wrong_answers]:
        print(line)
    print("-----")
        
        
def display_hint(hint):
    print(" ".join(hint))

def display_answer(answer):
    print(" ".join(answer))

def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer) 
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True
    
    
    
    while is_running:
        display_men(wrong_guesses)
        display_hint(hint)
        # display_answer(answer)
        
        guess = input("\nEnter a letter: ").upper()
        
        if len(guess) != 1 or not guess.isalpha():
            print("\nInvalid Input\n")
            continue
        
        if guess in guessed_letters:
            print(f"\n{guess} is already guessed\n")
            continue
        
        guessed_letters.add(guess)
        
        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
            
        else:
            wrong_guesses += 1
            
        if "_" not in hint:
            display_men(wrong_guesses)
            display_answer(answer)
            print("You Win !")
            is_running = False
        elif wrong_guesses >= len(hangman_art) - 1:
            display_men(wrong_guesses)
            display_answer(answer)
            print("You Loose!")
            is_running  = False

if __name__ == '__main__':
    main()

 
