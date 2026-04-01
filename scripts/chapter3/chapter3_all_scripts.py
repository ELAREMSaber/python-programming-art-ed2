# Chapter 3 — All Python code listings
# Reconstructed from the latest chapitre3.tex
# Each script is kept in the order in which it appears in the chapter.

###############################################################################
# Section: Introduction to Functions
# Subsection: Basic Structure of a Python Function
# Script: General structure of a Python function
###############################################################################
def function_name(parameters):
    """Optional documentation string (docstring)"""
    # Function body
    statements
    return result  # Optional return statement


###############################################################################
# Section: Defining and Calling Functions
# Subsection: The def Keyword
# Script: Defining a simple function
###############################################################################
def greet():
    """Display a greeting message."""
    print("Hello, world!")


###############################################################################
# Section: Defining and Calling Functions
# Subsection: Calling a Function
# Script: Calling a function
###############################################################################
def greet():
    """Display a greeting message."""
    print("Hello, world!")

# Call the function
greet()   # Hello, world!


###############################################################################
# Section: Defining and Calling Functions
# Subsection: Returning Values using return
# Script: Returning a value from a function
###############################################################################
def add(a, b):
    """Return the sum of two numbers."""
    result = a + b
    return result

# Call the function and store its result
sum_result = add(5, 3)  # sum_result is 8


###############################################################################
# Section: Defining and Calling Functions
# Subsection: Importance of Indentation
# Script: Incorrect indentation inside a function
###############################################################################
def display_message():
    message = "Learn Python"  # Correctly indented
     #print(message)  # Incorrect indentation causes an error


###############################################################################
# Section: Function Parameters and Arguments
# Subsection: Positional Arguments
# Script: Using positional arguments
###############################################################################
def display_full_name(first_name, last_name):
    print(f"{first_name} {last_name}")

display_full_name("John", "Doe")     # John Doe


###############################################################################
# Section: Function Parameters and Arguments
# Subsection: Keyword Arguments
# Script: Using keyword arguments
###############################################################################
def greet(time_of_day, name):
    print(f"Good {time_of_day}, {name}!")

greet(name="Alice", time_of_day="morning")    # Good morning, Alice!


###############################################################################
# Section: Function Parameters and Arguments
# Subsection: Default Arguments
# Script: Script 8
###############################################################################
def greet(name="Guest"):
    print(f"Hello, {name}!")

greet()        # Hello, Guest!
greet("Paul")  # Hello, Paul!


###############################################################################
# Section: Function Parameters and Arguments
# Subsection: Default Arguments
# Script: Avoiding mutable default arguments
###############################################################################
def append_value(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items


###############################################################################
# Section: Function Parameters and Arguments
# Subsection: Arbitrary Positional Arguments (*args)
# Script: Using *args
###############################################################################
def add_numbers(*args):
    return sum(args)

print(add_numbers(5, 10, 15))  # 30


###############################################################################
# Section: Function Parameters and Arguments
# Subsection: Arbitrary Keyword Arguments (**kwargs)
# Script: Using **kwargs
###############################################################################
def display_data(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
display_data(Name="Alice", Age=28, Job="Engineer")


###############################################################################
# Section: Function Parameters and Arguments
# Subsection: Parameter Passing: Pass by Value or Reference?
# Script: Modifying a mutable argument inside a function
###############################################################################
def modify_elements(items):
    items[0] = 99

numbers = [1, 2, 3]
modify_elements(numbers)
print(numbers)    # [99, 2, 3]


###############################################################################
# Section: Function Return Values
# Subsection: Using the return Statement
# Script: Returning a value from a function
###############################################################################
def square(num):
    return num * num

result = square(4)
print(result)     # 16


###############################################################################
# Section: Function Return Values
# Subsection: Multiple Return Values
# Script: Returning multiple values from a function
###############################################################################
def min_max(nums):
    return min(nums), max(nums)

lowest, highest = min_max([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5])
print(f"Lowest: {lowest}, Highest: {highest}")   # Lowest: 1, Highest: 9


###############################################################################
# Section: Function Return Values
# Subsection: The None Return Value
# Script: A function that returns None implicitly
###############################################################################
def greet(name):
    print(f"Hello, {name}!")

result = greet("Alice")
print(result)     # None


###############################################################################
# Section: Scope and Lifetime of Variables
# Subsection: Local Variables
# Script: A local variable inside a function
###############################################################################
def show_local_variable():
    local_var = "I'm a local variable"
    print(local_var)

show_local_variable() # I'm a local variable
# print(local_var)  # Error! local_var is not accessible outside the function.


###############################################################################
# Section: Scope and Lifetime of Variables
# Subsection: Global Variables
# Script: Accessing a global variable inside a function
###############################################################################
global_var = "I'm a global variable"

def show_global_variable():
    print(global_var)

show_global_variable()    # I'm a global variable


###############################################################################
# Section: Scope and Lifetime of Variables
# Subsection: The global Keyword
# Script: Using the global keyword
###############################################################################
counter = 0

def increment_counter():
    global counter
    counter += 1
    print(counter)

increment_counter()   # 1


###############################################################################
# Section: Scope and Lifetime of Variables
# Subsection: The nonlocal Keyword (for nested functions)
# Script: Using the nonlocal keyword
###############################################################################
def outer_function():
    outer_var = "I'm in the outer function"
    
    def inner_function():
        nonlocal outer_var
        outer_var = "Modified by inner function"
        print(outer_var)
    
    inner_function()
    print(outer_var)

outer_function()


###############################################################################
# Section: Anonymous ( lambda) Functions
# Subsection: Definition and Motivation
# Script: Comparing a regular function and a lambda function
###############################################################################
# Regular function definition
def square(x):
    return x**2

# Lambda function equivalent
square_lambda = lambda x: x**2


###############################################################################
# Section: Anonymous ( lambda) Functions
# Subsection: Syntax and Characteristics
# Script: Script 21
###############################################################################
add = lambda x, y: x + y
print(add(2, 3)) #  5


###############################################################################
# Section: Anonymous ( lambda) Functions
# Subsection: Practical Use Cases
# Script: Script 22
###############################################################################
points = [(1, 20), (7, 3), (2, 9), (0, 5)]
sorted_points = sorted(points, key=lambda p: p[1])
print(sorted_points) #  [(7, 3), (0, 5), (2, 9), (1, 20)]


###############################################################################
# Section: Anonymous ( lambda) Functions
# Subsection: Practical Use Cases
# Script: Script 23
###############################################################################
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: 2*x, numbers))
print(doubled) #  [2, 4, 6, 8, 10]


###############################################################################
# Section: Modules and Packages
# Subsection: What is a Module?
# Script: A simple function defined in a module
###############################################################################
def add(x, y):
    return x + y


###############################################################################
# Section: Modules and Packages
# Subsection: Creating and Using a Module
# Script: Importing and using a module
###############################################################################
import math_operations
result = math_operations.add(3, 4)
print(result)  # 7


###############################################################################
# Section: Modules and Packages
# Subsection: Importing Modules Using Aliases
# Script: Importing a module with an alias
###############################################################################
import math_operations as mo
result = mo.add(5, 6)
print(result)  # 11


###############################################################################
# Section: Modules and Packages
# Subsection: The from import Syntax
# Script: Importing an object directly from a module
###############################################################################
from math_operations import add
result = add(7, 8)
print(result)  # 15


###############################################################################
# Section: Modules and Packages
# Subsection: Organizing Modules into Packages
# Script: Importing a module from a package
###############################################################################
from operations import math_operations
result = math_operations.add(9, 10)
print(result)  # 19


###############################################################################
# Section: Modules and Packages
# Subsection: Using External Packages
# Script: Using an external package
###############################################################################
import requests

response = requests.get("https://api.github.com")
print(response.status_code)  # 200 (the HTTP status code)


###############################################################################
# Section: Function Documentation (Docstrings)
# Subsection: Single-line Docstrings
# Script: A function with a single-line docstring
###############################################################################
def add(x, y):
    """Return the sum of x and y."""
    return x + y


###############################################################################
# Section: Function Documentation (Docstrings)
# Subsection: Multi-line Docstrings
# Script: A function with a multi-line docstring
###############################################################################
def factorial(n):
    """
    Return the factorial of a number.

    The factorial of a number is the product of all positive integers up to that number.
    For example, factorial(4) is equal to 4 * 3 * 2 * 1 = 24.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


###############################################################################
# Section: Function Documentation (Docstrings)
# Subsection: Accessing Docstrings
# Script: Accessing a docstring with __doc__
###############################################################################
print(add.__doc__)   # Return the sum of x and y.


###############################################################################
# Section: Function Documentation (Docstrings)
# Subsection: Alternative Way to Access Docstrings
# Script: Accessing a docstring with help()
###############################################################################
help(add)


###############################################################################
# Section: Recursion
# Subsection: Base Case and Recursive Case
# Script: A simple recursive function
###############################################################################
def recursive_example(n):
    if n == 0:  # Base case
        return 0
    else:
        return n + recursive_example(n - 1)  # Recursive case


###############################################################################
# Section: Recursion
# Subsection: Examples: Factorial and Fibonacci
# Script: Recursive factorial and Fibonacci functions
###############################################################################
def factorial(n):
    """Calculate a factorial recursively."""
    if n == 0:  # Base case
        return 1
    else:
        return n * factorial(n - 1)  # Recursive case

def fibonacci(n):
    """Calculate the nth Fibonacci number recursively."""
    if n <= 1:  # Base cases
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)  # Recursive case


###############################################################################
# Section: Functional Programming Constructs
# Subsection: First-Class Functions
# Script: Functions as first-class objects
###############################################################################
def greet(name):
    return f"Hello, {name}"

say_hello = greet  # Assigning function to a variable
print(say_hello("Alice"))  # Hello, Alice


###############################################################################
# Section: Functional Programming Constructs
# Subsection: Higher-Order Functions
# Script: A simple higher-order function
###############################################################################
def apply(func, value):
    return func(value)

result = apply(lambda x: x*x, 5)  # Using lambda function as an argument
print(result)  # 25


###############################################################################
# Section: Functional Programming Constructs
# Subsection: Map, Filter, and Reduce Functions
# Script: Using map() on a list
###############################################################################
numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x*x, numbers))
print(squared)  # [1, 4, 9, 16]


###############################################################################
# Section: Functional Programming Constructs
# Subsection: Map, Filter, and Reduce Functions
# Script: Using filter() on a list
###############################################################################
numbers = [1, 2, 3, 4, 5]
evens = list(filter(lambda x: x%2 == 0, numbers))
print(evens)  #  [2, 4]


###############################################################################
# Section: Functional Programming Constructs
# Subsection: Map, Filter, and Reduce Functions
# Script: Using reduce() on a list
###############################################################################
from functools import reduce

numbers = [1, 2, 3, 4]
product = reduce(lambda x, y: x*y, numbers)
print(product)  # 24
