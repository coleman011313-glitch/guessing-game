import random

def play_game():
    number = random.randint(1, 10)

    guess = int(input("Guess a number between 1 and 10: "))

    if guess == number:
        print("Correct!")
    elif guess > number:
        print("Too high")
    else:
        print("Too low")

play_game()
