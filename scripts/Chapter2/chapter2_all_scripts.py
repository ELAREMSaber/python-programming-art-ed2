# Chapter 2 — All Python code listings
# Rebuilt from the latest chapitre2.tex
#
# Note: some scripts are interactive and expect user input.

###############################################################################
# Script 01
# Testing a simple if condition
###############################################################################
x = 5
if x > 3:
    print("x is greater than 3")


###############################################################################
# Script 02
# Classifying age with elif
###############################################################################
age = 16
if age < 13:
	print("Child")
elif age < 20:
	print("Teenager")


###############################################################################
# Script 03
# Classifying age with if-elif-else
###############################################################################
age = 21
if age < 13:
	print("Child")
elif age < 20:
	print("Teenager")
else:
	print("Adult")


###############################################################################
# Script 04
# Assigning a letter grade from a score
###############################################################################
score = 75
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")


###############################################################################
# Script 05
# Testing whether a number is even or odd
###############################################################################
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")


###############################################################################
# Script 06
# Using nested conditional statements
###############################################################################
x = 10
if x > 5:
    print("x is greater than 5")
    if x == 10:
        print("x is also 10")


###############################################################################
# Script 07
# Using a ternary operator to test parity
###############################################################################
number = 7
parity = "Even" if number % 2 == 0 else "Odd"
print(parity)  #  Odd


###############################################################################
# Script 08
# Repeating instructions with a while loop
###############################################################################
counter = 1
while counter <= 3:
    print(f"Loop {counter}")
    counter += 1


###############################################################################
# Script 09
# Iterating over a list with a for loop
###############################################################################
for i in [1, 2, 3]:
    print(f"Loop {i}")


###############################################################################
# Script 10
# Using continue and break in a loop
###############################################################################
for i in range(5):
    if i == 2:
        continue  # Skip the rest of the loop for i == 2
    elif i == 4:
        break  # Exit the loop when i == 4
    print(i)


###############################################################################
# Script 11
# Using nested loops to generate index pairs
###############################################################################
for i in range(3):
    for j in range(2):
        print(f"i = {i}, j = {j}")


###############################################################################
# Script 12
# Using the else clause with a loop
###############################################################################
for i in range(3):
    print(i)
else:
    print("Loop finished")


###############################################################################
# Script 13
# Iterating with range()
###############################################################################
for i in range(2, 5):
    print(i)


###############################################################################
# Script 14
# Creating a list of squares with a list comprehension
###############################################################################
numbers = [1, 2, 3, 4, 5]
squared = [x**2 for x in numbers]
print(squared)  # [1, 4, 9, 16, 25]


###############################################################################
# Script 15
# Filtering even squares with a list comprehension
###############################################################################
numbers = [1, 2, 3, 4, 5]
squared_even = [x**2 for x in numbers if x % 2 == 0]
print(squared_even)  # [4, 16]
