# Chapter 1 — All Python code listings
# Reconstructed from the latest chapitre1.tex
# Each script is kept in the order in which it appears in the chapter.


###############################################################################
# Section: What is Python?
# Subsection: The Zen of Python
# Script: The Zen of Python
###############################################################################
import this


###############################################################################
# Section: Your First Python Program
# Subsection: Writing the Program
# Script: Hello World in Python
###############################################################################
print("Hello, World!")


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: What is a Variable?
# Script: Defining a variable
###############################################################################
name = "Alice"


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Basic Data Types
# Subsubsection: Integers
# Script: Using integers
###############################################################################
age = 16
negative_number = -5


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Basic Data Types
# Subsubsection: Floats
# Script: Using floats
###############################################################################
pi_value = 3.14159
height = 5.9


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Basic Data Types
# Subsubsection: Strings
# Script: Using strings
###############################################################################
greeting = "Hello, World!"
quote = 'To be or not to be'
multiline_string = '''This is a
multiline
string.'''


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Basic Data Types
# Subsubsection: Booleans
# Script: Demonstrating booleans
###############################################################################
is_sunny = True
is_raining = False


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Composite Data Types
# Script: Creating and manipulating lists
###############################################################################
# A list can contain elements of different types.
person = ["Alice", 29, 1.68, True]  # name, age, height, student status

# Ordered access by index
print(person[0])  # Alice
print(person[2])  # 1.68

# Lists are mutable: we can modify an element in place.
person[1] = 30
print(person)  # ['Alice', 30, 1.68, True]


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Composite Data Types
# Script: Creating and manipulating tuples
###############################################################################
# A tuple is ordered: elements are accessible by index.
coordinates = (10.0, 20.0)
print(coordinates[1])  # 20.0

# A tuple can also be heterogeneous.
point = ("A", 10.0, 20.0)  # label, x, y
print(point[0])  # A

# Tuples are immutable: attempting to modify an element raises an error.
# coordinates[0] = 0.0  # TypeError


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Composite Data Types
# Script: Creating and manipulating sets
###############################################################################
unique_numbers = {1, 2, 3, 3}
print(unique_numbers)  # {1, 2, 3}; order may vary


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Composite Data Types
# Script: Creating and manipulating dictionaries
###############################################################################
capital = {"France": "Paris", "Italy": "Rome"}
print(capital["France"])  # Paris


###############################################################################
# Section: Variables and Basic Data Types
# Subsection: Type Function and Dynamic Typing
# Script: Demonstrating the type function
###############################################################################
int_var = 5
float_var = 3.14
bool_var = True
str_var = "Hello, Python!"
print(type(int_var))    # <class 'int'>
print(type(float_var))  # <class 'float'>
print(type(bool_var))   # <class 'bool'>
print(type(str_var))    # <class 'str'>


###############################################################################
# Section: Basic Input/Output
# Subsection: Reading Input From the Keyboard
# Script: Reading user input
###############################################################################
name = input("What is your name? ")


###############################################################################
# Section: Basic Input/Output
# Subsection: Reading Input From the Keyboard
# Script: Converting keyboard input
###############################################################################
age = int(input("Enter your age: "))
print(age + 1)


###############################################################################
# Section: Basic Input/Output
# Subsection: Writing Output to the Console
# Script: Displaying output
###############################################################################
print("Hello, programming world!")  # Output: Hello, programming world!


###############################################################################
# Section: Basic Input/Output
# Subsection: Formatting Output Using f-strings
# Script: Basic usage of f-strings
###############################################################################
age = 16
print(f"You are {age} years old.")


###############################################################################
# Section: Basic Input/Output
# Subsection: Formatting Output Using f-strings
# Script: Including expressions in f-strings
###############################################################################
x = 5
y = 3
print(f"The sum of {x} and {y} is {x+y}.")


###############################################################################
# Section: Comments and Documentation
# Subsection: Writing Comments in Python
# Script: Using comments in Python
###############################################################################
# This is a single-line comment
x = 5  # This comment explains the variable's purpose
# This comment spans multiple lines to
# explain more complex logic in the code below.
y = x + 3


###############################################################################
# Section: Comments and Documentation
# Subsection: Docstrings: Documenting Functions and Modules
# Script: Using docstrings in Python
###############################################################################
def add_numbers(x, y):
    """
    This function adds two numbers and returns the result.

    Parameters:
    - x: The first number.
    - y: The second number.

    Returns:
    - The sum of x and y.
    """
    return x + y


###############################################################################
# Section: Basic Operators
# Subsection: Arithmetic Operators
# Script: Arithmetic operators in Python
###############################################################################
x = 10
y = 3

addition = x + y  # results in 13
subtraction = x - y  # results in 7
multiplication = x * y  # results in 30
division = x / y  # results in approximately 3.3333
floor_division = x // y  # results in 3
modulo = x % y  # results in 1
exponentiation = x ** y  # results in 1000


###############################################################################
# Section: Basic Operators
# Subsection: Comparison Operators
# Script: Comparison operators in Python
###############################################################################
x = 5
y = 12

# Comparing numbers
equal = x == y  # results in False
not_equal = x != y  # results in True
greater_than = x > y  # results in False
less_than = x < y  # results in True
greater_than_or_equal_to = x >= y  # results in False
less_than_or_equal_to = x <= y  # results in True

# Comparing strings
string1 = "apple"
string2 = "banana"
strings_equal = string1 == string2  # results in False
# Alphabetical comparison
string_greater_than = string1 > string2  # results in False


###############################################################################
# Section: Basic Operators
# Subsection: Logical Operators
# Subsubsection: The NOT Operator
# Script: Logical operators in Python
###############################################################################
x = True
y = False

and_operator = x and y  # results in False
or_operator = x or y  # results in True
not_operator = not x  # results in False


###############################################################################
# Section: Basic Operators
# Subsection: Assignment Operators
# Subsubsection: Simple assignment
# Script: Simple assignment and name binding in Python
###############################################################################
x = 5
y = x  # y refers to the same integer value as x
x = 10  # x now refers to another integer value, y is unchanged

a = [1, 2, 3]
b = a  # b and a refer to the same list object

b.append(4)  # the list is modified in place
# a is now [1, 2, 3, 4], because a and b reference the same list


###############################################################################
# Section: Basic Operators
# Subsection: Assignment Operators
# Subsubsection: Augmented assignment
# Script: Augmented assignment operators in Python
###############################################################################
x = 5

x += 3  # equivalent to x = x + 3, x is now 8
x -= 2  # equivalent to x = x - 2, x is now 6
x *= 4  # equivalent to x = x * 4, x is now 24
x /= 8  # equivalent to x = x / 8, x is now 3.0 (a float)

n = 17
n //= 3  # equivalent to n = n // 3, n is now 5
n %= 4  # equivalent to n = n % 4, n is now 1
n **= 2  # equivalent to n = n ** 2, n is now 1

values = [10, 20]
values += [30]  # list concatenation, values is now [10, 20, 30]


###############################################################################
# Section: Basic Operators
# Subsection: Assignment Operators
# Subsubsection: Multiple assignment, unpacking, and variable exchange
# Script: Multiple assignment and swapping variables in Python
###############################################################################
# Multiple assignment
a, b, c = 1, 2, 3

# Unpacking a sequence
point = (4.0, 7.5)
x, y = point  # x is 4.0, y is 7.5

# Swapping variables (no temporary variable needed)
u = 10
v = 25
u, v = v, u  # u is 25, v is 10

# Chained assignment (same value assigned to several names)
p = q = 0  # p is 0 and q is 0
