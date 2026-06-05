import random

number = random.randint(1,30)
guess = None
attempts = 0

print("choosing number between 1 and 30")

while guess != number:
    guess = int(input("Guess the number:"))
    attempts += 1

    if guess<number:
        print("too low")

    elif guess>number:
        print("too high")

    else:
        print(f"you guessed it {attempts} attempts.")