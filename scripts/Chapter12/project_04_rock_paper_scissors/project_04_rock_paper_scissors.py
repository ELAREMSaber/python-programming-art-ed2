"""A Rock Paper Scissors game with input validation and repeated rounds"""

import random

def get_user_choice():
    """
    Ask the user to enter rock, paper, or scissors.
    Short forms are also accepted.
    Repeat the request until a valid answer is provided.
    """
    valid_choices = {"rock", "paper", "scissors"}
    shortcuts = {"r": "rock", "p": "paper", "s": "scissors"}

    while True:
        choice = input("Choose rock, paper, or scissors: ").strip().lower()

        if choice in valid_choices:
            return choice

        if choice in shortcuts:
            return shortcuts[choice]

        print("Invalid input. Please enter rock, paper, or scissors.")

def get_computer_choice():
    """
    Return a random move for the computer.
    """
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(user_choice, computer_choice):
    """
    Compare the two moves and return the result of the round.
    """
    if user_choice == computer_choice:
        return "It is a draw."

    winning_cases = {
        ("rock", "scissors"),
        ("paper", "rock"),
        ("scissors", "paper")
    }

    if (user_choice, computer_choice) in winning_cases:
        return "You win."

    return "You lose."

def play_game():
    """
    Run the game and allow the user to play several rounds.
    """
    print("Welcome to Rock Paper Scissors!")

    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"\nYou chose: {user_choice}")
        print(f"The computer chose: {computer_choice}")
        print(determine_winner(user_choice, computer_choice))

        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thank you for playing!")
            break

if __name__ == "__main__":
    play_game()
