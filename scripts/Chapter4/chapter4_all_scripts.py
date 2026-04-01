# Chapter 4   All Python code listings
# Reconstructed from the latest chapitre4.tex
# Each script is kept in the order in which it appears in the chapter.

###############################################################################
# Section: Python's Built-in Collection Types
# Subsection: Mutable vs. Immutable Collections
# Script: Mutability versus immutability in Python collections
###############################################################################
# Mutable collection: a list can be modified in place.
my_list = [1, 2, 3]
my_list[0] = 10
print(f'Modified list: {my_list}')  # Modified list: [10, 2, 3]

# Immutable collection: a tuple cannot be modified in place.
my_tuple = (1, 2, 3)
# my_tuple[0] = 10  # Raises a TypeError


###############################################################################
# Section: Lists and List Operations
# Subsection: Creating and Accessing Lists
# Script: Creating a list and accessing its elements
###############################################################################
# Creating a list
fruits = ["apple", "banana", "cherry"]

# Accessing an element by index
first_fruit = fruits[0]
print(first_fruit)  # apple


###############################################################################
# Section: Lists and List Operations
# Subsection: Mastering List Operations in Python
# Subsubsection: Adding and Removing Elements
# Script: Adding and removing elements in a list
###############################################################################
fruits = ["apple", "banana", "cherry"]

fruits.append("date")        # Add at the end
fruits.remove("apple")       # Remove the first occurrence of "apple"
fruits.insert(1, "kiwi")     # Insert at index 1

print(fruits)  # ['banana', 'kiwi', 'cherry', 'date']


###############################################################################
# Section: Lists and List Operations
# Subsection: Mastering List Operations in Python
# Subsubsection: Sorting and Reversing
# Script: Sorting and reversing a list
###############################################################################
fruits = ["banana", "kiwi", "cherry", "date"]

fruits.sort()
print(fruits)  # ['banana', 'cherry', 'date', 'kiwi']

fruits.reverse()
print(fruits)  # ['kiwi', 'date', 'cherry', 'banana']


###############################################################################
# Section: Lists and List Operations
# Subsection: Mastering List Operations in Python
# Subsubsection: Using Built-in Functions
# Script: Using built-in functions with lists
###############################################################################
numbers = [10, 20, 30, 40]

print(len(numbers))  # 4
print(sum(numbers))  # 100


###############################################################################
# Section: Lists and List Operations
# Subsection: Mastering List Operations in Python
# Subsubsection: Table of Common Python List Methods
# Script: Demonstrating common list methods
###############################################################################
fruits = ["apple", "banana", "cherry", "apple"]

fruits.append("date")
print(fruits)  # ['apple', 'banana', 'cherry', 'apple', 'date']

fruits.insert(1, "kiwi")
print(fruits)  # ['apple', 'kiwi', 'banana', 'cherry', 'apple', 'date']

fruits.remove("apple")
print(fruits)  # ['kiwi', 'banana', 'cherry', 'apple', 'date']

popped = fruits.pop(2)
print(popped)  # cherry
print(fruits)  # ['kiwi', 'banana', 'apple', 'date']

index_of_apple = fruits.index("apple")
print(index_of_apple)  # 2

apple_count = fruits.count("apple")
print(apple_count)  # 1

fruits.sort()
print(fruits)  # ['apple', 'banana', 'date', 'kiwi']

fruits.reverse()
print(fruits)  # ['kiwi', 'date', 'banana', 'apple']

fruits.clear()
print(fruits)  # []


###############################################################################
# Section: Lists and List Operations
# Subsection: List Comprehensions
# Script: A list comprehension
###############################################################################
numbers = [1, 2, 3, 4, 5]
squared_numbers = [x**2 for x in numbers]
print(squared_numbers)  # [1, 4, 9, 16, 25]


###############################################################################
# Section: Lists and List Operations
# Subsection: Indexing and Slicing in Lists
# Subsubsection: Basic Slicing
# Script: Basic slicing in lists
###############################################################################
fruits = ["apple", "banana", "cherry", "date", "elderberry"]

first_two = fruits[:2]
print(first_two)  # ['apple', 'banana']

middle_slice = fruits[1:4]
print(middle_slice)  # ['banana', 'cherry', 'date']


###############################################################################
# Section: Lists and List Operations
# Subsection: Indexing and Slicing in Lists
# Subsubsection: Negative Indexing
# Script: Negative indexing and reversing a list
###############################################################################
fruits = ["apple", "banana", "cherry", "date", "elderberry"]

last_two = fruits[-2:]
print(last_two)  # ['date', 'elderberry']

reverse_list = fruits[::-1]
print(reverse_list)  # ['elderberry', 'date', 'cherry', 'banana', 'apple']


###############################################################################
# Section: Lists and List Operations
# Subsection: Indexing and Slicing in Lists
# Subsubsection: Omitting Indices
# Script: Slicing with omitted indices
###############################################################################
fruits = ["apple", "banana", "cherry", "date", "elderberry"]

all_but_first = fruits[1:]
print(all_but_first)  # ['banana', 'cherry', 'date', 'elderberry']

all_but_last = fruits[:-1]
print(all_but_last)  # ['apple', 'banana', 'cherry', 'date']


###############################################################################
# Section: Lists and List Operations
# Subsection: Indexing and Slicing in Lists
# Subsubsection: Slicing with Step
# Script: Slicing with a step parameter
###############################################################################
fruits = ["apple", "banana", "cherry", "date", "elderberry"]

every_second = fruits[::2]
print(every_second)  # ['apple', 'cherry', 'elderberry']


###############################################################################
# Section: Lists and List Operations
# Subsection: Nested Lists
# Script: A matrix represented as a nested list
###############################################################################
matrix = [[1, 2], [3, 4], [5, 6]]

element = matrix[1][0]
print(element)  # 3


###############################################################################
# Section: Lists and List Operations
# Subsection: Copying Lists: Shallow vs. Deep Copy
# Script: Shallow and deep copying of a list with nested elements
###############################################################################
import copy

original_list = [1, 2, [3, 4]]

shallow_copied_list = copy.copy(original_list)
deep_copied_list = copy.deepcopy(original_list)

print(id(original_list), id(original_list[2]))
print(id(shallow_copied_list), id(shallow_copied_list[2]))
print(id(deep_copied_list), id(deep_copied_list[2]))

original_list[2][0] = 99

print(original_list)         # [1, 2, [99, 4]]
print(shallow_copied_list)   # [1, 2, [99, 4]]
print(deep_copied_list)      # [1, 2, [3, 4]]


###############################################################################
# Section: Tuples
# Subsection: Defining and Understanding Tuples
# Script: Defining a tuple
###############################################################################
# Defining a tuple
sample_tuple = (1, "apple", 3.14)
print(sample_tuple)  # (1, 'apple', 3.14)


###############################################################################
# Section: Tuples
# Subsection: Accessing Tuple Elements
# Script: Accessing an element of a tuple
###############################################################################
sample_tuple = (1, "apple", 3.14)

element = sample_tuple[1]
print(element)  # apple


###############################################################################
# Section: Tuples
# Subsection: Immutability of Tuples
# Script: Illustrating tuple immutability
###############################################################################
sample_tuple = (1, "apple", 3.14)

# sample_tuple[1] = "banana"  # Raises a TypeError


###############################################################################
# Section: Tuples
# Subsection: Tuple Unpacking
# Script: Tuple unpacking into separate variables
###############################################################################
sample_tuple = (1, "apple", 3.14)

x, y, z = sample_tuple
print(f'x = {x}')  # x = 1
print(f'y = {y}')  # y = apple
print(f'z = {z}')  # z = 3.14


###############################################################################
# Section: Tuples
# Subsection: Exploring Tuple Methods
# Script: Using common tuple methods
###############################################################################
mystery_tuple = (1, 2, 3, 1, 4, 1)

count_of_ones = mystery_tuple.count(1)
print(count_of_ones)  # 3

index_of_two = mystery_tuple.index(2)
print(index_of_two)  # 1


###############################################################################
# Section: Tuples
# Subsection: Manipulating Tuple Data via Lists
# Script: Converting a tuple into a list and back into a tuple
###############################################################################
my_tuple = (0, 1, 2, 3)

my_list = list(my_tuple)
my_list.append(4)
my_list[0] = -1

my_modified_tuple = tuple(my_list)
print(my_modified_tuple)  # (-1, 1, 2, 3, 4)


###############################################################################
# Section: Sets
# Subsection: Creating and Exploring Sets
# Script: Creating and modifying a set
###############################################################################
# Creating a set with heterogeneous hashable elements
my_set = {1, "apple", 3.14, (5, 6)}
print(my_set)  # Example output: {1, 'apple', 3.14, (5, 6)}; order may vary

# Adding an element
my_set.add("banana")
print(my_set)  # Example output: {1, 3.14, 'apple', (5, 6), 'banana'}; order may vary

# Removing an element
my_set.remove(3.14)
print(my_set)  # Example output: {1, 'apple', (5, 6), 'banana'}; order may vary


###############################################################################
# Section: Sets
# Subsection: Basic Operations on Sets
# Script: Basic operations on sets
###############################################################################
A = {1, "apple", (2, 3)}
B = {"apple", (4, 5), 1}

union_set = A | B
print(union_set)  # {1, 'apple', (2, 3), (4, 5)}; order may vary

intersection_set = A & B
print(intersection_set)  # {1, 'apple'}; order may vary

difference_A_B = A - B
print(difference_A_B)  # {(2, 3)}; order may vary

difference_B_A = B - A
print(difference_B_A)  # {(4, 5)}; order may vary


###############################################################################
# Section: Sets
# Subsection: Mathematical Operations on Numeric Sets
# Script: Mathematical operations on numeric sets
###############################################################################
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A | B)  # {1, 2, 3, 4, 5, 6}; order may vary
print(A & B)  # {3, 4}; order may vary
print(A - B)  # {1, 2}; order may vary


###############################################################################
# Section: Sets
# Subsection: Set Comprehensions
# Script: A set comprehension
###############################################################################
numbers = [1, 1, 2, 2, 3, 4, 5]
unique_squared = {x**2 for x in numbers}
print(unique_squared)  # {1, 4, 9, 16, 25}; order may vary


###############################################################################
# Section: Sets
# Subsection: Set Comprehensions
# Script: A filtered set comprehension
###############################################################################
numbers = [1, 2, 3, 4, 5, 6]
even_squared = {x**2 for x in numbers if x % 2 == 0}
print(even_squared)  # {4, 16, 36}; order may vary


###############################################################################
# Section: Sets
# Subsection: Working with Frozensets
# Subsubsection: Creating Frozensets
# Script: Creating a frozenset
###############################################################################
immutable_set = frozenset([1, 2, 3, 4, 5])
print(immutable_set)  # frozenset({1, 2, 3, 4, 5})


###############################################################################
# Section: Sets
# Subsection: Working with Frozensets
# Subsubsection: Using Frozensets as Dictionary Keys
# Script: Using frozensets as dictionary keys
###############################################################################
frozen_dict = {
    frozenset([1, 2, 3]): "ABC",
    frozenset([4, 5, 6]): "DEF"
}

print(frozen_dict[frozenset([1, 2, 3])])  # ABC


###############################################################################
# Section: Sets
# Subsection: Working with Frozensets
# Subsubsection: Set Operations on Frozensets
# Script: Set operations on frozensets
###############################################################################
A = frozenset([1, 2, 3, 4])
B = frozenset([3, 4, 5, 6])

union_result = A | B
print(union_result)  # frozenset({1, 2, 3, 4, 5, 6}); order may vary

intersection_result = A & B
print(intersection_result)  # frozenset({3, 4}); order may vary

difference_result = A - B
print(difference_result)  # frozenset({1, 2}); order may vary

print(A)  # frozenset({1, 2, 3, 4}); order may vary
print(B)  # frozenset({3, 4, 5, 6}); order may vary


###############################################################################
# Section: Dictionaries
# Subsection: Creating and Accessing Dictionaries
# Script: Creating and accessing a dictionary
###############################################################################
# Creating a dictionary
my_dict = {"name": "John", "age": 30, "city": "New York"}

# Accessing a value by its key
print(my_dict["name"])  # John


###############################################################################
# Section: Dictionaries
# Subsection: Dictionary Methods and Operations
# Script: Using common dictionary methods
###############################################################################
my_dict = {"name": "Alice", "age": 25, "city": "Paris"}

print(my_dict.keys())    # dict_keys(['name', 'age', 'city'])
print(my_dict.values())  # dict_values(['Alice', 25, 'Paris'])
print(my_dict.items())   # dict_items([('name', 'Alice'), ('age', 25), ('city', 'Paris')])

print(my_dict.get("name"))  # Alice

update_dict = {"city": "London", "country": "UK"}
my_dict.update(update_dict)
print(my_dict)  # {'name': 'Alice', 'age': 25, 'city': 'London', 'country': 'UK'}

my_dict.pop("country")
print(my_dict)  # {'name': 'Alice', 'age': 25, 'city': 'London'}

my_dict.clear()
print(my_dict)  # {}


###############################################################################
# Section: Dictionaries
# Subsection: Dictionary Comprehensions
# Script: A basic dictionary comprehension
###############################################################################
squared = {x: x**2 for x in (2, 3, 4)}
print(squared)  # {2: 4, 3: 9, 4: 16}


###############################################################################
# Section: Dictionaries
# Subsection: Dictionary Comprehensions
# Script: Building a dictionary from a list of words
###############################################################################
words = ["apple", "banana", "cherry"]
word_length = {word: len(word) for word in words}
print(word_length)  # {'apple': 5, 'banana': 6, 'cherry': 6}


###############################################################################
# Section: Dictionaries
# Subsection: Dictionary Comprehensions
# Script: A conditional dictionary comprehension
###############################################################################
numbers = range(1, 10)
even_squares = {x: x**2 for x in numbers if x % 2 == 0}
print(even_squares)  # {2: 4, 4: 16, 6: 36, 8: 64}


###############################################################################
# Section: Dictionaries
# Subsection: Nesting Dictionaries
# Script: A nested dictionary representing employee records
###############################################################################
employees = {
    "employee1": {"name": "John", "age": 30, "department": "Marketing"},
    "employee2": {"name": "Jane", "age": 25, "department": "IT"}
}


###############################################################################
# Section: Dictionaries
# Subsection: Nesting Dictionaries
# Subsubsection: Accessing Nested Data
# Script: Accessing data in a nested dictionary
###############################################################################
employees = {
    "employee1": {"name": "John", "age": 30, "department": "Marketing"},
    "employee2": {"name": "Jane", "age": 25, "department": "IT"}
}

jane_department = employees["employee2"]["department"]
print(jane_department)  # IT


###############################################################################
# Section: Dictionaries
# Subsection: Nesting Dictionaries
# Subsubsection: Modifying Nested Data
# Script: Modifying data in a nested dictionary
###############################################################################
employees = {
    "employee1": {"name": "John", "age": 30, "department": "Marketing"},
    "employee2": {"name": "Jane", "age": 25, "department": "IT"}
}

employees["employee2"]["age"] = 26
print(employees["employee2"]["age"])  # 26


###############################################################################
# Section: Dictionaries
# Subsection: Merging and Updating Dictionaries
# Subsubsection: Using the update() Method
# Script: Updating a dictionary with update()
###############################################################################
dict1 = {"name": "Alice", "age": 25}
dict2 = {"age": 30, "city": "New York"}

dict1.update(dict2)
print(dict1)  # {'name': 'Alice', 'age': 30, 'city': 'New York'}


###############################################################################
# Section: Dictionaries
# Subsection: Merging and Updating Dictionaries
# Subsubsection: Using the Unpacking Operator **
# Script: Merging dictionaries with the unpacking operator
###############################################################################
dict1 = {"name": "Alice", "age": 25}
dict2 = {"age": 30, "city": "New York"}

merged_dict = {**dict1, **dict2}
print(merged_dict)  # {'name': 'Alice', 'age': 30, 'city': 'New York'}


###############################################################################
# Section: Dictionaries
# Subsection: Merging and Updating Dictionaries
# Subsubsection: Using the Unpacking Operator **
# Script: Effect of unpacking order when merging dictionaries
###############################################################################
dict1 = {"name": "Alice", "age": 25}
dict2 = {"age": 30, "city": "New York"}

merged_dict = {**dict2, **dict1}
print(merged_dict)  # {'age': 25, 'city': 'New York', 'name': 'Alice'}


###############################################################################
# Section: Iterating through Collections
# Subsection: Using the for Loop with Collections
# Script: Iterating over a list
###############################################################################
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)  # apple, then banana, then cherry


###############################################################################
# Section: Iterating through Collections
# Subsection: Using the for Loop with Collections
# Script: Iterating over a dictionary by keys
###############################################################################
person = {"name": "John", "age": 30}

for key in person:
    print(key, person[key])  # name John, then age 30


###############################################################################
# Section: Iterating through Collections
# Subsection: Using the for Loop with Collections
# Script: Iterating over a set
###############################################################################
unique_numbers = {1, 2, 3}

for num in unique_numbers:
    print(num)  # The order may vary because sets are unordered


###############################################################################
# Section: Iterating through Collections
# Subsection: The items(), keys(), and values() Dictionary Methods
# Script: Iterating through a dictionary with items(), keys(), and values()
###############################################################################
person = {"name": "John", "age": 30}

for key, value in person.items():
    print(key, value)  # name John, then age 30

print("***")

for key in person.keys():
    print(key, person[key])  # name John, then age 30

print("***")

for value in person.values():
    print(value)  # John, then 30


###############################################################################
# Section: Iterating through Collections
# Subsection: Iterating Through Nested Collections
# Script: Iterating through a list of dictionaries
###############################################################################
team = [
    {"name": "John", "role": "Manager"},
    {"name": "Jane", "role": "Developer"}
]

for member in team:
    for key, value in member.items():
        print(f"{key}: {value}")


###############################################################################
# Section: Iterating through Collections
# Subsection: Using enumerate() with Lists and Tuples
# Script: Using enumerate() during iteration
###############################################################################
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")
    # Index 0: apple
    # Index 1: banana
    # Index 2: cherry


###############################################################################
# Section: Iterating through Collections
# Subsection: Iterators and Generators
# Subsubsection: Iterators
# Script: Creating and using an iterator from a tuple
###############################################################################
fruits = ("apple", "banana", "cherry")
fruit_iterator = iter(fruits)

print(next(fruit_iterator))  # apple
print(next(fruit_iterator))  # banana
print(next(fruit_iterator))  # cherry


###############################################################################
# Section: Iterating through Collections
# Subsection: Iterators and Generators
# Subsubsection: Generators
# Script: A generator producing an unbounded sequence of integers
###############################################################################
def get_infinite_numbers():
    num = 0
    while True:
        yield num
        num += 1

infinite_numbers = get_infinite_numbers()

print(next(infinite_numbers))  # 0
print(next(infinite_numbers))  # 1
print(next(infinite_numbers))  # 2
