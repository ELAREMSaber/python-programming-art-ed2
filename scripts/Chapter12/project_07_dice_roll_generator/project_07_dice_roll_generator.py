"""A dice roll generator with repeated trials and frequency counting"""

import random

def get_positive_integer(prompt):
    """
    Ask the user for a positive integer.
    Repeat the request until a valid value is entered.
    """
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter an integer greater than zero.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

def roll_die(num_sides):
    """
    Return one random outcome for a die with the given number of sides.
    """
    return random.randint(1, num_sides)

def count_frequencies(results, num_sides):
    """
    Count how many times each possible value appears in the results.
    """
    frequencies = {}

    for value in range(1, num_sides + 1):
        frequencies[value] = results.count(value)

    return frequencies

def main():
    """
    Run the dice roll generator.
    """
    print("Dice Roll Generator")
    print("This program simulates the repeated rolling of a die.\n")

    num_sides = get_positive_integer("Enter the number of sides of the die: ")
    num_rolls = get_positive_integer("Enter the number of rolls to generate: ")

    results = []

    for _ in range(num_rolls):
        results.append(roll_die(num_sides))

    frequencies = count_frequencies(results, num_sides)

    print("\nGenerated rolls:")
    print(results)

    print("\nFrequencies:")
    for value in range(1, num_sides + 1):
        print(f"{value}: {frequencies[value]}")

if __name__ == "__main__":
    main()
