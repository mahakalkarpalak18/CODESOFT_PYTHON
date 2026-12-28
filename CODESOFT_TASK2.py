
# Rock Paper Scissors Game

user_score = 0
computer_score = 0

print("===== ROCK PAPER SCISSORS =====")

while True:

    user = input("\nChoose rock, paper or scissors: ").lower()

    if user != "rock" and user != "paper" and user != "scissors":
        print("Invalid choice! Try again.")
        continue

    if computer_score < user_score:
        computer = "rock"

    elif computer_score > user_score:
        computer = "paper"

    else:
        computer = "scissors"

    print("Your choice:", user)
    print("Computer choice:", computer)

    if user == computer:
        print("It's a Tie!")

    elif user == "rock" and computer == "scissors":
        print("You Win!")
        user_score += 1

    elif user == "paper" and computer == "rock":
        print("You Win!")
        user_score += 1

    elif user == "scissors" and computer == "paper":
        print("You Win!")
        user_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    print("\nYour Score:", user_score)
    print("Computer Score:", computer_score)

    play = input("\nDo you want to play again? yes/no: ").lower()

    if play != "yes":
        print("\n===== FINAL SCORE =====")
        print("Your Score:", user_score)
        print("Computer Score:", computer_score)
        print("Thank you for playing!")
        break
