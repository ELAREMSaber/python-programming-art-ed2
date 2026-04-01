"""Chapter 9 - Basic Algorithms: course scripts.

This file gathers the main Python scripts presented in chapter 9.
The code is organized by section so that each example can be read,
studied, and executed independently.
"""

from __future__ import annotations

import random
from typing import Iterable, Sequence


# ---------------------------------------------------------------------------
# Introductory algorithmic examples (adapted from the chapter's pseudocode)
# ---------------------------------------------------------------------------

def find_largest_number(values: Sequence[int | float]) -> int | float:
    """Return the largest value in a non-empty sequence."""
    if not values:
        raise ValueError("values must not be empty")

    maximum = values[0]
    for number in values:
        if number > maximum:
            maximum = number
    return maximum



def factorial_iterative(n: int) -> int:
    """Compute n! iteratively for a non-negative integer n."""
    if n < 0:
        raise ValueError("n must be non-negative")

    result = 1
    for k in range(1, n + 1):
        result *= k
    return result


# ---------------------------------------------------------------------------
# Search algorithms
# ---------------------------------------------------------------------------

def linear_search(arr: Sequence[int | float | str], target: int | float | str) -> int:
    """Search for target in arr using linear search.

    Return the index of target if found, otherwise return -1.
    """
    # Examine the list from left to right.
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Stop as soon as the target is found.

    # The target does not appear in the list.
    return -1



def binary_search(arr: Sequence[int | float | str], target: int | float | str) -> int:
    """Search for target in a sorted list arr using binary search.

    Return the index of target if found, otherwise return -1.
    """
    # Start with the entire search interval.
    low = 0
    high = len(arr) - 1

    while low <= high:
        # Select the middle of the current interval.
        mid = (low + high) // 2
        guess = arr[mid]

        if guess == target:
            return mid  # The target has been found.
        if guess > target:
            high = mid - 1  # Continue in the left half.
        else:
            low = mid + 1  # Continue in the right half.

    # The target does not appear in the list.
    return -1



def guessing_game(low: int, high: int) -> None:
    """Simulate a guessing game using the logic of binary search.

    A random number is chosen between low and high, and the program
    repeatedly guesses the middle of the current interval.
    """
    answer = random.randint(low, high)
    print(f"The chosen number is between {low} and {high}.")

    while low <= high:
        # Guess the middle of the remaining interval.
        guess = (low + high) // 2
        print(f"Guess: {guess}")

        if guess < answer:
            print("No, bigger.")
            low = guess + 1
        elif guess > answer:
            print("No, smaller.")
            high = guess - 1
        else:
            print("Yes, found!")
            break



def demo_in_operator() -> None:
    """Show simple uses of Python's in operator."""
    # Search in a list.
    numbers = [1, 2, 3, 4, 5]
    is_present = 3 in numbers
    print(is_present)  # True

    # Search in a string.
    message = "Hello, world!"
    is_found = "world" in message
    print(is_found)  # True


# ---------------------------------------------------------------------------
# Sorting algorithms
# ---------------------------------------------------------------------------

def bubble_sort(arr: list[int | float]) -> None:
    """Sort arr in increasing order using bubble sort.

    Print the list after each pass.
    """
    n = len(arr)
    for i in range(n - 1):
        # Compare adjacent elements in the unsorted part.
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

        # Display the state of the list after each complete pass.
        print(f"Step {i + 1}: {arr}")



def insertion_sort(arr: list[int | float]) -> None:
    """Sort the list arr in increasing order using insertion sort.

    Print the list after each insertion step.
    """
    for i in range(1, len(arr)):
        # Store the element that must be inserted.
        key = arr[i]
        j = i - 1

        # Shift larger elements one position to the right.
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # Insert the element into its correct position.
        arr[j + 1] = key
        print(f"Step {i}: {arr}")



def selection_sort(arr: list[int | float]) -> None:
    """Sort the list arr in increasing order using selection sort.

    Print the list after each selection step.
    """
    for i in range(len(arr) - 1):
        # Assume that the first unsorted element is the minimum.
        min_idx = i

        # Search for the smallest element in the unsorted part.
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j

        # Place the smallest element at the next sorted position.
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        print(f"Step {i + 1}: {arr}")



def demo_sort_method() -> None:
    """Show how list.sort() works on lists."""
    # Sorting a list of numbers.
    numbers = [3, 1, 4, 1, 5, 9, 2, 6]
    numbers.sort()
    print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]

    # Sorting a list of strings.
    words = ["banana", "apple", "cherry"]
    words.sort()
    print(words)  # ['apple', 'banana', 'cherry']



def demo_sorted_function() -> None:
    """Show how sorted() returns a new sorted list."""
    # Sorting a tuple without modifying the original object.
    fruits = ("banana", "apple", "cherry")
    sorted_fruits = sorted(fruits)
    print(sorted_fruits)  # ['apple', 'banana', 'cherry']


# ---------------------------------------------------------------------------
# Demonstration block
# ---------------------------------------------------------------------------

def main() -> None:
    """Run all chapter 9 course examples."""
    print("=== Introductory algorithmic examples ===")
    values = [12, 7, 19, 3, 15]
    print("Largest number:", find_largest_number(values))
    print("Factorial of 5:", factorial_iterative(5))

    print("\n=== Linear search ===")
    numbers = [4, 7, 1, 9, 3]
    print(linear_search(numbers, 9))  # 3
    print(linear_search(numbers, 5))  # -1

    print("\n=== Binary search ===")
    sorted_numbers = [1, 3, 5, 7, 9, 11]
    print(binary_search(sorted_numbers, 7))  # 3
    print(binary_search(sorted_numbers, 4))  # -1

    print("\n=== Binary search guessing game ===")
    guessing_game(1, 20)

    print("\n=== The in operator ===")
    demo_in_operator()

    print("\n=== Bubble sort ===")
    example_list = [64, 34, 25, 12, 22, 11, 9]
    print("Original list:", example_list)
    bubble_sort(example_list)

    print("\n=== Insertion sort ===")
    example_list = [9, 5, 1, 4, 3]
    print("Original list:", example_list)
    insertion_sort(example_list)

    print("\n=== Selection sort ===")
    example_list = [29, 10, 14, 37, 13]
    print("Original list:", example_list)
    selection_sort(example_list)

    print("\n=== sort() method ===")
    demo_sort_method()

    print("\n=== sorted() function ===")
    demo_sorted_function()


if __name__ == "__main__":
    main()
