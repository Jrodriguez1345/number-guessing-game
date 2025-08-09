import random

print("Welcome to the Number Guessing Game!")
answer = random.randint(1, 100)
guess_counter = 0
guess = None
while guess != answer:
    guess = int(input("Guess a number between 1 and 100: "))
    guess_counter += 1
    if guess < answer:
        print("Too low! Try again.")
    elif guess > answer:
        print("Too high! Try again.")
    else:
        print("You guessed it in ",guess_counter, "attempts!")
