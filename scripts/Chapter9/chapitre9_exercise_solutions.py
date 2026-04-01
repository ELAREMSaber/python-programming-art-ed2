"""Chapter 9 - Basic Algorithms: exercise solution scripts.

This file follows exactly the numbering of the exercises in chapitre9.tex.
When an exercise is conceptual and does not correspond to a Python script in the
chapter, a short comment is kept so that the numbering remains aligned.
"""

from __future__ import annotations


###############################################################################
# Exercise 1
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Define what an algorithm is. Then give one example of an algorithm drawn from
# everyday life.


###############################################################################
# Exercise 2
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Explain why correctness and efficiency are both important when evaluating an
# algorithm.


###############################################################################
# Exercise 3
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Distinguish between a general procedure and an algorithm.


###############################################################################
# Exercise 4
################# Solution: linear search
###############################################################################
def linear_search(arr: list[int | float | str], target: int | float | str) -> int:
    """Return the index of target in arr if it is found, or -1 otherwise."""
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


numbers = [4, 7, 1, 9, 3]
print(linear_search(numbers, 9))  # 3
print(linear_search(numbers, 5))  # -1


###############################################################################
# Exercise 5
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Explain the worst-case and average-case behavior of linear search.


###############################################################################
# Exercise 6
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Give a concrete example of a situation in which binary search is more
# appropriate than linear search.


###############################################################################
# Exercise 7
################# Solution: binary search
###############################################################################
def binary_search(arr: list[int | float | str], target: int | float | str) -> int:
    """Return the index of target in the sorted list arr if found, or -1 otherwise."""
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


sorted_numbers = [1, 3, 5, 7, 9, 11]
print(binary_search(sorted_numbers, 7))  # 3
print(binary_search(sorted_numbers, 4))  # -1


###############################################################################
# Exercise 8
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Apply bubble sort step by step to [7, 3, 9, 2, 5] and write the state of the
# list after each pass.
# Pass 1: [3, 7, 2, 5, 9]
# Pass 2: [3, 2, 5, 7, 9]
# Pass 3: [2, 3, 5, 7, 9]
# Pass 4: [2, 3, 5, 7, 9]


###############################################################################
# Exercise 9
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Explain when insertion sort is usually more suitable than bubble sort.


###############################################################################
# Exercise 10
################# Solution: selection sort
###############################################################################
def selection_sort(arr: list[int | float]) -> None:
    """Sort arr in increasing order using selection sort and display each pass."""
    for i in range(len(arr) - 1):
        min_idx = i

        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        print(f"Pass {i + 1}: {arr}")


numbers = [8, 4, 16, -2, 2, 7, 1]
print("Original list:", numbers)
selection_sort(numbers)


###############################################################################
# Exercise 11
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Compare bubble sort, insertion sort, and selection sort in terms of method,
# number of operations, and general efficiency.


###############################################################################
# Exercise 12
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Explain the meaning of Big O notation in the analysis of algorithms.


###############################################################################
# Exercise 13
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Determine the time complexity of the proposed code fragments.


###############################################################################
# Exercise 14
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Explain what space complexity measures and how it differs from time
# complexity.


###############################################################################
# Exercise 15
################# Conceptual exercise: no standalone Python script in chapitre9.tex
###############################################################################
# Rank the following orders of growth from the most efficient to the least
# efficient: O(1), O(n), O(log n), O(n^2), O(2^n).


###############################################################################
# Exercise 16
################# Solution: merging two sorted lists
###############################################################################
def merge_sorted_lists(list1: list[int | float], list2: list[int | float]) -> list[int | float]:
    """Merge two sorted lists into one sorted list."""
    merged: list[int | float] = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    while i < len(list1):
        merged.append(list1[i])
        i += 1

    while j < len(list2):
        merged.append(list2[j])
        j += 1

    return merged


a = [1, 4, 7]
b = [2, 3, 8, 9]
print(merge_sorted_lists(a, b))  # [1, 2, 3, 4, 7, 8, 9]


###############################################################################
# Exercise 17
################# Solution: optimized bubble sort
###############################################################################
def optimized_bubble_sort(arr: list[int | float]) -> list[int | float]:
    """Sort arr using bubble sort with early stopping."""
    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


numbers = [2, 4, 5, 1, 7]
print(optimized_bubble_sort(numbers))  # [1, 2, 4, 5, 7]


###############################################################################
# Exercise 18
################# Solution: two numbers with a given sum
###############################################################################
def has_two_sum(numbers: list[int | float], target: int | float) -> bool:
    """Return True if two distinct numbers in the list have sum target."""
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return True
    return False


values = [2, 5, 11, 7]
print(has_two_sum(values, 9))   # True
print(has_two_sum(values, 20))  # False


###############################################################################
# Exercise 19
################# Solution: iterative factorial
###############################################################################
def factorial(n: int) -> int:
    """Compute the factorial of a non-negative integer n iteratively."""
    if n < 0:
        raise ValueError("n must be non-negative")

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


print(factorial(5))  # 120
