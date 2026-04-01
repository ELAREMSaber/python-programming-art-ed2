# Chapter 3  Solutions to exercises
# Reconstructed from the latest chapitre3.tex
# Each exercise block is preserved in chapter order.

###############################################################################
# Exercise 1
###############################################################################
def hello_world():
    print("Hello, World!")
hello_world()    # Hello, World!


###############################################################################
# Exercise 2
###############################################################################
def add_numbers(a, b):
    return a + b
result = add_numbers(5, 3)
print(result)  # 8   


###############################################################################
# Exercise 3
###############################################################################
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

result = factorial(5)
print(result)    # 120


###############################################################################
# Exercise 4
###############################################################################
multiply = lambda x, y: x * y

result = multiply(7, 8)
print(result)  # 56


###############################################################################
# Exercise 5
###############################################################################
def square(n):
    return n * n

def square_list(numbers):
    return list(map(square, numbers))
# Example usage:
numbers = [1, 2, 3, 4, 5]
squared_numbers = square_list(numbers)
print(squared_numbers) # [1, 4, 9, 16, 25]


###############################################################################
# Exercise 6
###############################################################################
def is_even(n):
    return n % 2 == 0

def filter_even(numbers):
    return list(filter(is_even, numbers))

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = filter_even(numbers)
print(even_numbers)  # [2, 4, 6, 8, 10]


###############################################################################
# Exercise 7
###############################################################################
def add(a, b):
    """
    Add two numbers and return their sum.

    Parameters:
    - a: First number.
    - b: Second number.

    Returns:
    Sum of a and b.
    """
    return a + b

# Access and print the docstring
print(add.__doc__)


###############################################################################
# Exercise 8
###############################################################################
def display_args(*args, **kwargs):
    """
    Display an arbitrary number of positional and keyword arguments.

    Parameters:
    *args: Positional arguments.
    **kwargs: Keyword arguments.
    """
    # Print positional arguments
    for arg in args:
        print(arg)

    # Print keyword arguments
    for key, value in kwargs.items():
        print(f"{key} = {value}")
# Test the function
display_args(1, 2, 3, a=4, b=5, c=6)


###############################################################################
# Exercise 9
###############################################################################
global_var = "I am a global variable"

def demonstrate_scope():
    local_var = "I am a local variable"
    print(local_var)   # I am a local variable
    print(global_var)  # I am a global variable

demonstrate_scope()
print(global_var)      # I am a global variable

# print(local_var)     # This would raise a NameError


###############################################################################
# Exercise 10
###############################################################################
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Example: To find the 6th number in the Fibonacci sequence
result = fibonacci(6)
print(f"The 6th number in the Fibonacci sequence is: {result}")


###############################################################################
# Exercise 11
###############################################################################
from functools import reduce

def product_of_numbers(lst):
    return reduce(lambda x, y: x * y, lst)

numbers = [1, 2, 3, 4, 5]
result = product_of_numbers(numbers)
print(result)   # 120


###############################################################################
# Exercise 12
###############################################################################
def incrementer(n):
    def add(x):
        return x + n
    return add

# Create an incrementer function that adds 5
add_five = incrementer(5)

print(add_five(10))  #  15
print(add_five(25))  #  30


###############################################################################
# Exercise 13
###############################################################################
# Solution script 1
# math_module.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Undefined (Division by zero)"

# Solution script 2
# main.py

from math_module import add

result = add(5, 3)
print(result)  # 8


###############################################################################
# Exercise 14
###############################################################################
def is_prime(n):
    if n <= 1:
        return False
    
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    
    return True

# Test the function
number = 17
if is_prime(number):
    print(f"{number} is a prime number.")
else:
    print(f"{number} is not a prime number.")

###############################################################################
# Exercise 15
###############################################################################
def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
# Usage example:
result = gcd(56, 98)
print(result)    # 14


###############################################################################
# Exercise 16
###############################################################################
def letter_count(s):
    # Initializing an empty dictionary
    count_dict = {}    
    # Iterating over the string
    for char in s:
        # Ignoring spaces and non-letter characters
        if char.isalpha():
            # Converting to lowercase for case-insensitivity
            char = char.lower()            
            # Incrementing the count or setting it to 1 if not in dictionary
            count_dict[char] = count_dict.get(char, 0) + 1            
    return count_dict
# Usage example:
string_input = "Hello, World!"
result = letter_count(string_input)
print(result)  # {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}


###############################################################################
# Exercise 17
###############################################################################
import math

def find_lcm(num1, num2):
    gcd = math.gcd(num1, num2)
    lcm = abs(num1 * num2) // gcd
    return lcm
# Example usage:
print(find_lcm(12, 18))  # 36
print(find_lcm(5, 7))    # 35
print(find_lcm(21, 6))   # 42


###############################################################################
# Exercise 18
###############################################################################
def add(x, y):
    return x + y
def multiply(x, y):
    return x * y
def operate(func, x, y):
    return func(x, y)
# Example usage:
print(operate(add, 5, 3))      # 8 
print(operate(multiply, 4, 6)) # 24  


###############################################################################
# Exercise 19
###############################################################################
def multiplication_table(list1, list2):
    # Initialize an empty list to store the rows of the multiplication table
    result_table = []
    # Iterate over each element in list1
    for x in list1:
        # For each element in list1, initialize a new row in the table
        row = []
        # Iterate over each element in list2
        for y in list2:
            # Multiply the elements from list1 and list2
            product = x * y
            # Append the product to the current row
            row.append(product)
        # After finishing with one element from list1, add the completed row to the table
        result_table.append(row)
    # Return the complete multiplication table
    return result_table
# Example usage:
list1 = [1, 3, 5, 7]
list2 = [2, 4, 6]
table = multiplication_table(list1, list2)
# This will print a list of lists where each sublist is a row of the multiplication table
print(table) # [[2, 4, 6], [6, 12, 18], [10, 20, 30], [14, 28, 42]]
