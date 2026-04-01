# Chapter 1 — Solutions to exercises
# Reconstructed from the latest chapitre1.tex


###############################################################################
# Exercise 1
###############################################################################
# The Zen of Python emphasizes clarity, simplicity, readability, and explicitness.
# One of its best-known aphorisms is:
# "There should be one, and preferably only one, obvious way to do it."
# (No Python code for this exercise.)


###############################################################################
# Exercise 2
###############################################################################
print("Hello, World!")


###############################################################################
# Exercise 3
###############################################################################
name = "Alice Johnson"
print(name)  # Alice Johnson


###############################################################################
# Exercise 4
###############################################################################
x = 5
y = 7
print("Sum:", x + y)         # Sum: 12
print("Difference:", x - y)  # Difference: -2
print("Product:", x * y)     # Product: 35


###############################################################################
# Exercise 5
###############################################################################
# 4
# (No Python code for this exercise.)


###############################################################################
# Exercise 6
###############################################################################
# = is the assignment operator used to bind a name to a value.
# == is the comparison operator used to test whether two values are equal.
# (No Python code for this exercise.)


###############################################################################
# Exercise 7
###############################################################################
# A single-line comment begins with # and is used for brief explanatory notes.
# A docstring is a string literal, often written with triple quotes, placed at the
# beginning of a module, class, or function in order to provide structured
# documentation.
# (No Python code for this exercise.)


###############################################################################
# Exercise 8
###############################################################################
# It is the floor-division operator. It returns the greatest integer less than or
# equal to the exact quotient.
# (No Python code for this exercise.)


###############################################################################
# Exercise 9
###############################################################################
name = "Alice"
print(f"My name is {name} and I am learning Python.")


###############################################################################
# Exercise 10
###############################################################################
a = 10
b = 20
a, b = b, a
# The result could be printed as:
print(f"a={a} and b={b}")  # a=20 and b=10


###############################################################################
# Exercise 11
###############################################################################
user_input = input("Enter something: ")
print(user_input)


###############################################################################
# Exercise 12
###############################################################################
# input() reads data entered by the user and returns it as a string.
# print() displays data on the console.
# (No Python code for this exercise.)


###############################################################################
# Exercise 13
###############################################################################
# To explain code, make it readable, and provide documentation.
# (No Python code for this exercise.)


###############################################################################
# Exercise 14
###############################################################################
# 9
# (No Python code for this exercise.)


###############################################################################
# Exercise 15
###############################################################################
# / returns the exact quotient as a floating-point number.
# For example, 7 / 2 gives 3.5.
#
# // performs floor division.
# For example, 7 // 2 gives 3.
# (No Python code for this exercise.)


###############################################################################
# Exercise 16
###############################################################################
pi = 3.14159
print(round(pi, 3))  # 3.142


###############################################################################
# Exercise 17
###############################################################################
# and, or, not.
# Example: True and False returns False.
# (No Python code for this exercise.)


###############################################################################
# Exercise 18
###############################################################################
age = int(input("Enter your age: "))
if 13 <= age <= 19:
    print("You are a teenager.")
else:
    print("You are not a teenager.")


###############################################################################
# Exercise 19
###############################################################################
multi_line_string = """
This is a multi-line string.
It spans multiple lines.
"""
print(multi_line_string)


###############################################################################
# Exercise 20
###############################################################################
# Understanding basic data types and operators is essential because these notions
# are used in nearly all later programs. They are necessary for writing
# expressions, manipulating values, testing conditions, and constructing more
# advanced algorithms.
# (No Python code for this exercise.)


###############################################################################
# Exercise 21
###############################################################################
# Step 1: Ask the user for their first name and store it in a variable.
first_name = input("Please enter your first name: ")
# Step 2: Ask the user for their last name and store it in a variable.
last_name = input("Please enter your last name: ")
# Step 3: Ask the user for their age and store it in a variable.
# We use int() to convert the age input from string to an integer.
age = int(input("Please enter your age: "))
# Step 4: Use an f-string to format and print the information.
# F-strings provide a way to embed expressions inside string literals, using curly braces {}.
print(f"Hello, {first_name} {last_name}. You are {age} years old.")


###############################################################################
# Exercise 22
###############################################################################
# Python script to demonstrate various arithmetic operations
# Step 1: Ask the user to input two numbers, x and y.
x = float(input("Enter the first number (x): "))
y = float(input("Enter the second number (y): "))
# Check if the second number is zero to avoid division by zero errors.
if y == 0:
    print("Division by zero is not allowed. Please enter a non-zero number for y.")
else:
    # Step 2: Calculate and print the result of the division x/y.
    division = x / y
    print(f"{x} / {y} = {division}")
    # Step 3: Calculate and print the result of the integer division x//y.
    integer_division = x // y
    print(f"{x} // {y} = {integer_division}")
    # Step 4: Calculate and print the result of the modulo operation x%y.
    modulo = x % y
    print(f"{x} % {y} = {modulo}")
    # Step 5: Calculate and print the result of raising x to the power y (x**y).
    exponentiation = x ** y
    print(f"{x} ** {y} = {exponentiation}")
