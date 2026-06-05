import random
import time

min_val = 1
max_val = 6
roll_again = "yes"

while True:
    if roll_again == "yes":
        print("Rolling...")
        time.sleep(2)
        print("Rolling value:")
        print(random.randint(min_val, max_val))
    elif roll_again == "no":
        print("It's okay, maybe next time!")
        break
    else:
        print("Invalid input, please enter 'yes' or 'no'.")

    roll_again = input("Do you want to roll again? (yes/no): ").lower()
