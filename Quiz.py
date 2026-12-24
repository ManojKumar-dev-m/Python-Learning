#Python Quiz

#It is An example program to understand the Collections and Looping through Collections.
#It is a Quiz Game which has 5 questions of each 4 Options want to select the Correct option to get Score.
#Marvel Based Quiz
questions = (
    "Who is the First Avenger",
    "Who is the One with Red Color Suit",
    "Who is the God with an Hammmer",
    "Who is the Super-Hero Kid",
    "Who has the Glorious Purpose"
)

options = (
    ("A. Iron Man", "B. Captain America", "C. Hulk", "D. Thor"),
    ("A. Iron Man", "B. Captain America", "C. Hulk", "D. Thor"),
    ("A. Iron Man", "B. Captain America", "C. Hulk", "D. Thor"),
    ("A. Loki", "B. Spider-Man", "C. Punisher", "D. Falcon"),
    ("A. Loki", "B. Spider-Man", "C. Punisher", "D. Falcon")
)

answers = ("B", "A", "D", "B", "A")
guesses = []
score = 0
question_num = 0

print("Welcome to the Quiz!")
print("The Questions Based on the Marvel!")
print()
for question in questions:
    print(question)
    for option in options[question_num]:
        print(option)
    answer = input("Enter (A, B, C, D): ").upper()
    guesses.append(answer)

    if guesses[question_num] == answers[question_num]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")
        print(f"{answers[question_num]} is the Correct answer!")


    question_num += 1

    print("---------------------")

print("---------------------")
print("       Results       ")
print("---------------------")

print("Answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

print(f"Score is {int(score / len(questions) * 100)}%")