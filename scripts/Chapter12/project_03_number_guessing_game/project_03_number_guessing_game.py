"""A number guessing game with input validation and score tracking"""

import random

def display_best_score(best_scores):
    """
    Display the best score recorded during the current session.
    A lower score indicates fewer attempts.
    """
    if not best_scores:
        print("No score has been recorded yet.")
    else:
        print(f"Best score so far: {min(best_scores)} attempt(s).")

def get_valid_guess():
    """
    Ask the user for an integer between 1 and 10.
    Repeat the request until a valid value is entered.
    """
    while True:
        try:
            guess = int(input("Choose a number between 1 and 10: "))
            if 1 <= guess <= 10:
                return guess
            print("Please enter an integer between 1 and 10.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

def play_game():
    """
    Run the number guessing game.
    The player may choose to play several rounds.
    """
    best_scores = []

    print("Welcome to the Number Guessing Game!")
    player_name = input("Enter your name: ")
    print(f"Hello, {player_name}!")

    play_again = input("Would you like to start the game? (yes/no): ").strip().lower()

    while play_again == "yes":
        secret_number = random.randint(1, 10)
        attempts = 0

        display_best_score(best_scores)

        while True:
            guess = get_valid_guess()
            attempts += 1

            if guess < secret_number:
                print("The secret number is higher.")
            elif guess > secret_number:
                print("The secret number is lower.")
            else:
                print("Correct! You found the secret number.")
                print(f"You needed {attempts} attempt(s).")
                best_scores.append(attempts)
                break

        play_again = input("Would you like to play another round? (yes/no): ").strip().lower()

    print("Thank you for playing!")

if __name__ == "__main__":
    play_game()
