import random

print("Welcome to the Number Guessing Game!")
answer = random.randint(1, 100)

guess = None
while guess != answer:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess < answer:
        print("Too low! Try again.")
    elif guess > answer:
        print("Too high! Try again.")
    else:
        print("You guessed it!")