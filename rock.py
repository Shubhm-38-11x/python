import random

options = ["rock", "paper", "scissors"]
while True:
    print("\nChoose Rock, Paper, or Scissors (or type 'quit' to exit):")
    user = input("Your choice: ").lower()

    if user == "quit":
        print("Thanks for playing")
        break

    computer = random.choice(options)
    print("Computer chose:", computer)
    
    if user == computer:
        print("It's a tie!")
    elif user == "rock" and computer == "scissors":
        print("You win")
    elif user == "paper" and computer == "rock":
        print("You win")
    elif user == "scissors" and computer == "paper":
        print("You win")
    else:
        print("Computer wins")
