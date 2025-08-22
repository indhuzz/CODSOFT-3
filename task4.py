import random

def get_user_choice():
    print("\nChoose one: Rock, Paper, or Scissors")
    user_choice = input("Your choice: ").lower()
    while user_choice not in ["rock", "paper", "scissors"]:
        user_choice = input("Invalid input. Please choose Rock, Paper, or Scissors: ").lower()
    return user_choice

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "win"
    else:
        return "lose"

def display_result(user, computer, result):
    print(f"\nYou chose: {user.capitalize()}")
    print(f"Computer chose: {computer.capitalize()}")
    if result == "tie":
        print("It's a Tie!")
    elif result == "win":
        print("🎉 You Win!")
    else:
        print("💻 Computer Wins!")

def play_game():
    user_score = 0
    computer_score = 0

    while True:
        user = get_user_choice()
        computer = get_computer_choice()
        result = determine_winner(user, computer)

        display_result(user, computer, result)

        if result == "win":
            user_score += 1
        elif result == "lose":
            computer_score += 1

        print(f"\nScore => You: {user_score} | Computer: {computer_score}")

        again = input("\nDo you want to play again? (yes/no): ").lower()
        if again != "yes":
            print("\nThanks for playing! Final Score:")
            print(f"You: {user_score} | Computer: {computer_score}")
            break


play_game()
