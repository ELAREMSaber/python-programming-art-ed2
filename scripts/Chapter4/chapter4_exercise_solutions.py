# Chapter 4 — Solutions to exercises
# Reconstructed from the latest chapitre4.tex
# Each exercise block is preserved in chapter order.

###############################################################################
# Exercise 1
###############################################################################
even_numbers = []

for i in range(1, 11):
    even_numbers.append(2 * i)

print(even_numbers)  # [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]


###############################################################################
# Exercise 2
###############################################################################
movie_titles = (
    "The Shawshank Redemption",
    "The Godfather",
    "Pulp Fiction",
    "The Dark Knight",
    "Forrest Gump"
)

print(movie_titles[2])  # Pulp Fiction


###############################################################################
# Exercise 3
###############################################################################
fruits = {"apple", "banana", "cherry", "date", "elderberry"}

fruits.add("fig")
fruits.remove("apple")

print(fruits)  # Example output: {'banana', 'cherry', 'date', 'elderberry', 'fig'}


###############################################################################
# Exercise 4
###############################################################################
student = {
    "name": "John Doe",
    "age": 16,
    "grade": 10,
    "school": "Springfield High"
}

print(student)  # {'name': 'John Doe', 'age': 16, 'grade': 10, 'school': 'Springfield High'}


###############################################################################
# Exercise 5
###############################################################################
book = {
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "publication_year": 1925,
    "genre": "Novel"
}

print(book["title"])             # The Great Gatsby
print(book["author"])            # F. Scott Fitzgerald
print(book["publication_year"])  # 1925
print(book["genre"])             # Novel


###############################################################################
# Exercise 6
###############################################################################
student = {
    "name": "John Doe",
    "age": 16,
    "grade": "11th",
    "school": "Springfield High"
}

for key in student:
    print(key)
    # name
    # age
    # grade
    # school


###############################################################################
# Exercise 7
###############################################################################
student = {
    "name": "John Doe",
    "age": 16,
    "grade": "11th",
    "school": "Springfield High"
}

for value in student.values():
    print(value)
    # John Doe
    # 16
    # 11th
    # Springfield High


###############################################################################
# Exercise 8
###############################################################################
student = {
    "name": "John Doe",
    "grade": 10,
    "school": "High School"
}

print("Using items():")
for key, value in student.items():
    print(key, ":", value)

print("\nUsing keys():")
for key in student.keys():
    print(key)

print("\nUsing values():")
for value in student.values():
    print(value)


###############################################################################
# Exercise 9
###############################################################################
squares = [num**2 for num in range(1, 11)]

print(squares)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


###############################################################################
# Exercise 10
###############################################################################
original_dict = {"a": 1, "b": 2, "c": 3}

swapped_dict = {value: key for key, value in original_dict.items()}

print(swapped_dict)  # {1: 'a', 2: 'b', 3: 'c'}


###############################################################################
# Exercise 11
###############################################################################
colors = ["red", "green", "blue", "yellow", "purple"]

for index, color in enumerate(colors):
    print(f"Index: {index}, Color: {color}")
    # Index: 0, Color: red
    # Index: 1, Color: green
    # Index: 2, Color: blue
    # Index: 3, Color: yellow
    # Index: 4, Color: purple


###############################################################################
# Exercise 12
###############################################################################
fruits = {"apple", "banana", "cherry"}

fruits.add("orange")
print(fruits)  # Example output: {'apple', 'banana', 'cherry', 'orange'}

fruits.remove("banana")
print(fruits)  # Example output: {'apple', 'cherry', 'orange'}

more_fruits = {"grape", "pineapple"}
all_fruits = fruits.union(more_fruits)

print(all_fruits)  # Example output: {'apple', 'cherry', 'orange', 'grape', 'pineapple'}


###############################################################################
# Exercise 13
###############################################################################
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

union_result = set_a | set_b
intersection_result = set_a & set_b
difference_result = set_a - set_b

print(union_result)         # {1, 2, 3, 4, 5, 6}; order may vary
print(intersection_result)  # {3, 4}; order may vary
print(difference_result)    # {1, 2}; order may vary


###############################################################################
# Exercise 14
###############################################################################
fruits_tuple = ("apple", "banana", "cherry", "date")

fruits_list = list(fruits_tuple)
fruits_list[2] = "blueberry"

modified_tuple = tuple(fruits_list)

print(fruits_tuple)    # ('apple', 'banana', 'cherry', 'date')
print(fruits_list)     # ['apple', 'banana', 'blueberry', 'date']
print(modified_tuple)  # ('apple', 'banana', 'blueberry', 'date')


###############################################################################
# Exercise 15
###############################################################################
students = {
    "student1": {"name": "Alice", "age": 16, "grade": "10th"},
    "student2": {"name": "Bob", "age": 17, "grade": "11th"},
    "student3": {"name": "Charlie", "age": 18, "grade": "12th"}
}

for student_id, details in students.items():
    print(student_id)
    for key, value in details.items():
        print(f"{key}: {value}")
    print()


###############################################################################
# Exercise 16
###############################################################################
def flatten_list(nested_list):
    flat_list = []

    for sublist in nested_list:
        for item in sublist:
            flat_list.append(item)

    return flat_list

nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
flattened = flatten_list(nested)

print(flattened)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]


###############################################################################
# Exercise 17
###############################################################################
numbers = [1, 2, 3, 4, 5]

squares = (n**2 for n in numbers)

for square in squares:
    print(square)
    # 1
    # 4
    # 9
    # 16
    # 25


###############################################################################
# Exercise 18
###############################################################################
import copy

original_list = [[1, 2, 3], [4, 5, 6]]

shallow_copy = copy.copy(original_list)
deep_copy = copy.deepcopy(original_list)

original_list[0][0] = 999

print(original_list)  # [[999, 2, 3], [4, 5, 6]]
print(shallow_copy)   # [[999, 2, 3], [4, 5, 6]]
print(deep_copy)      # [[1, 2, 3], [4, 5, 6]]


###############################################################################
# Exercise 19
###############################################################################
fs1 = frozenset([1, 2, 3, 4, 5])
fs2 = frozenset([4, 5, 6, 7, 8])

print(fs1)            # frozenset({1, 2, 3, 4, 5}); order may vary
print(fs2)            # frozenset({4, 5, 6, 7, 8}); order may vary
print(fs1 | fs2)      # frozenset({1, 2, 3, 4, 5, 6, 7, 8}); order may vary
print(fs1 & fs2)      # frozenset({4, 5}); order may vary
print(fs1 - fs2)      # frozenset({1, 2, 3}); order may vary


###############################################################################
# Exercise 20
###############################################################################
def frequency_counter(items_list):
    frequency_dict = {}

    for item in items_list:
        if item in frequency_dict:
            frequency_dict[item] += 1
        else:
            frequency_dict[item] = 1

    return frequency_dict

sample_list = ["apple", "banana", "apple", "orange", "banana", "apple"]
result = frequency_counter(sample_list)

print(result)  # {'apple': 3, 'banana': 2, 'orange': 1}


###############################################################################
# Exercise 21
###############################################################################
def recursive_sum(lst):
    total = 0
    for item in lst:
        if isinstance(item, list):
            total += recursive_sum(item)
        else:
            total += item
    return total


def flatten_list(lst):
    flat_list = []
    for item in lst:
        if isinstance(item, list):
            flat_list.extend(flatten_list(item))
        else:
            flat_list.append(item)
    return flat_list


nested_list = [1, 2, [3, 4, [5, 6]], 7]

total_sum = recursive_sum(nested_list)
flat_list = flatten_list(nested_list)

is_even = lambda x: x % 2 == 0
even_sum = sum(filter(is_even, flat_list))

print(total_sum)  # 28
print(flat_list)  # [1, 2, 3, 4, 5, 6, 7]
print(even_sum)   # 12


###############################################################################
# Exercise 22
###############################################################################
# Solution script 1: Defining the module statistics_module
# statistics_module.py

def mean(numbers):
    """Return the arithmetic mean of a non-empty list of numbers."""
    return sum(numbers) / len(numbers)


def median(numbers):
    """Return the median of a non-empty list of numbers."""
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    middle = n // 2

    if n % 2 == 0:
        return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2
    return sorted_numbers[middle]


def mode(numbers):
    """Return a list containing the most frequent value or values."""
    frequencies = {}

    for number in numbers:
        frequencies[number] = frequencies.get(number, 0) + 1

    max_frequency = max(frequencies.values())
    return [key for key, value in frequencies.items() if value == max_frequency]

# Solution script 2: Using the module statistics_module in a separate script
from statistics_module import mean, median, mode

data = [1, 2, 2, 3, 4, 4, 4, 5, 5]

print(mean(data))    # 3.3333333333333335
print(median(data))  # 4
print(mode(data))    # [4]
