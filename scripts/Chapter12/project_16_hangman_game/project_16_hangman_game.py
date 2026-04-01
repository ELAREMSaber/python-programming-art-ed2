"""Console-based Hangman game"""

import random

def choose_word():
    """Randomly selects a word from a list."""
    words = ['python', 'programming', 'hangman', 'challenge', 'computer']
    return random.choice(words)

def update_displayed_word(guess, secret_word, displayed_word):
    """Updates the displayed word based on the player's guess."""
    return ''.join([guess if secret_word[i] == guess else displayed_word[i] for i in range(len(secret_word))])

def display_hangman(attempts_remaining):
    """Display the current state of the hangman based on remaining attempts."""
    stages = [
        # Final state: head, torso, both arms, and both legs
        """
           ------
           |    |
           |    O
           |   \\|/
           |    |
           |   / \\
          ---
        """,
        # Head, torso, both arms, one leg
        """
           ------
           |    |
           |    O
           |   \\|/
           |    |
           |   / 
          ---
        """,
        # Head, torso, both arms
        """
           ------
           |    |
           |    O
           |   \\|/
           |    |
           |    
          ---
        """,
        # Head, torso, and one arm
        """
           ------
           |    |
           |    O
           |   \\|
           |    |
           |    
          ---
        """,
        # Head and torso
        """
           ------
           |    |
           |    O
           |    |
           |    |
           |    
          ---
        """,
        # Head only
        """
           ------
           |    |
           |    O
           |    
           |    
           |    
          ---
        """,
        # Initial empty state
        """
           ------
           |    |
           |    
           |    
           |    
           |    
          ---
        """
    ]
    return stages[6 - attempts_remaining]

def play_hangman():
    secret_word = choose_word()
    displayed_word = '_' * len(secret_word)  # Initial displayed word is all underscores
    guessed_letters = set()
    attempts_remaining = 6  # Total incorrect guesses allowed

    print("Welcome to Hangman!")
    print(display_hangman(attempts_remaining))
    print(f"The word has {len(secret_word)} letters: {displayed_word}")

    while attempts_remaining > 0 and '_' in displayed_word:
        print(f"\nAttempts remaining: {attempts_remaining}")
        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:  # Validate input
            print("Please enter a single alphabetical character.")
            continue

        if guess in guessed_letters:
            print("You've already guessed that letter. Try another one.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            displayed_word = update_displayed_word(guess, secret_word, displayed_word)
            print("Good guess:", displayed_word)
            if '_' not in displayed_word:
                print("Congratulations! You've won!")
        else:
            attempts_remaining -= 1
            print(f"Sorry, '{guess}' is not in the word.")
            print(display_hangman(attempts_remaining))

        if attempts_remaining == 0:
            print(display_hangman(attempts_remaining))
            print(f"\nGame Over. The word was '{secret_word}'. Better luck next time!")

if __name__ == '__main__':
    play_hangman()
