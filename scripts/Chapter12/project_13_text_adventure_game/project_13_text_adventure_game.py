"""Text-based adventure game"""

def get_choice(prompt, valid_choices):
    """
    Ask the user for a choice and repeat the question
    until a valid answer is entered.
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer in valid_choices:
            return answer
        print(f"Invalid choice. Please choose one of: {', '.join(valid_choices)}.")

def play_game():
    """
    Run the text-based adventure game.
    """
    print("Welcome to the Adventure Game!")
    print("Your mission is to find the treasure.\n")

    # First decision
    choice1 = get_choice(
        "You are at a crossroads. Do you go 'left' or 'right'? ",
        ["left", "right"]
    )

    if choice1 == "right":
        print("You fall into a hole. Game over.")
        return

    # Second decision
    choice2 = get_choice(
        "You arrive at a lake. Do you 'wait' for a boat or 'swim' across? ",
        ["wait", "swim"]
    )

    if choice2 == "swim":
        print("You are attacked in the water. Game over.")
        return

    # Third decision
    choice3 = get_choice(
        "You reach an island and see three doors: 'red', 'yellow', and 'blue'. Which one do you choose? ",
        ["red", "yellow", "blue"]
    )

    if choice3 == "yellow":
        print("You found the treasure. You win!")
    elif choice3 == "red":
        print("You enter a room full of fire. Game over.")
    else:
        print("You enter a room of wild beasts. Game over.")

def main():
    """
    Start the game and allow the player to play again.
    """
    while True:
        play_game()
        again = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if again != "yes":
            print("Thank you for playing!")
            break

        print()

if __name__ == "__main__":
    main()
