import random

print("=================================")
print("      BATTLE RPS ARENA")
print("         SK-RPS-26")
print("=================================")

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

while True:

    print("\nChoose:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("\nGame Over")
        print("Your Score:", user_score)
        print("Computer Score:", computer_score)
        print("Thank You For Playing")
        break

    if choice == "1":
        user = "rock"

    elif choice == "2":
        user = "paper"

    elif choice == "3":
        user = "scissors"

    else:
        print("Invalid Choice")
        continue

    computer = random.choice(choices)

    print("\nYou chose:", user)
    print("Computer chose:", computer)

    if user == computer:

        print("It's a Tie!")

    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):

        print("You Win!")
        user_score += 1

    else:

        print("Computer Wins!")
        computer_score += 1

    print("\nCurrent Score")
    print("You:", user_score)
    print("Computer:", computer_score)