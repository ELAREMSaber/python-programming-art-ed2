# Chapter 2 — Solutions to exercises
# Rebuilt from the latest chapitre2.tex
#
# Note: some scripts are interactive and expect user input.

###############################################################################
# Exercise 1
# Dividing two user-provided numbers
###############################################################################
#  Get input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
    
# Perform the division
result = num1 / num2
    
#  Display the result
print(f"{num1} divided by {num2} is {result}")


###############################################################################
# Exercise 2
# Generating the even numbers from 1 to 20
###############################################################################
# Using list comprehension to get even numbers
even_numbers = [x for x in range(1, 21) if x % 2 == 0]
print(even_numbers)


###############################################################################
# Exercise 3
# Generating the squares of the numbers from 1 to 5
###############################################################################
number_squares = [x**2 for x in range(1, 6)]
print(number_squares)  # [1, 4, 9, 16, 25]


###############################################################################
# Exercise 4
# Skipping the number 5 with continue
###############################################################################
# Step 1: Create a loop to iterate through numbers from 1 to 10
for number in range(1, 11):

    # Step 2: Check if the current number is 5
    if number == 5:
        # Step 3: Skip the current iteration
        continue
    
    # Step 4: Print the number
    print(number)


###############################################################################
# Exercise 5
# Generating the first five positive even numbers
###############################################################################
even_numbers = [x for x in range(2, 11, 2)]
print(even_numbers)  # [2, 4, 6, 8, 10]


###############################################################################
# Exercise 6
# Printing a 5×5 grid of asterisks
###############################################################################
for i in range(5):
    print(5*'*')


###############################################################################
# Exercise 7
# Using the else clause in a for loop
###############################################################################
numbers = [1, 3, 5, 7, 9, 11, 13, 15]

for num in numbers:
    if num < 0:
        print(f"Found a negative number: {num}")
        break
else:
    print("No negative number was found.")


###############################################################################
# Exercise 8
# Computing a factorial with a loop
###############################################################################
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Test the function
number = int(input("Enter a number to find its factorial: "))
if number < 0:
    print("Please enter a non-negative integer.")
else:
    print(f"The factorial of {number} is {factorial(number)}.")


###############################################################################
# Exercise 9
# Counting down from 10 to 1 with range()
###############################################################################
# Step 1: Define the range
for num in range(10, 0, -1): # Start at 10, stop before 0, decrement by 1
    # Step 2 & 3: Iterate and print
    print(num)


###############################################################################
# Exercise 10
# Excluding multiples of 3 with a list comprehension
###############################################################################
# Step 1: Define the list comprehension
numbers = [num for num in range(1, 21) if num % 3 != 0]

# Step 2: Print the list
print(numbers) #  [1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20]


###############################################################################
# Exercise 11
# Finding the smallest element in a list
###############################################################################
# Step 1: Initialize a list
numbers = [34, 12, 89, 5, 23, 74]

# Step 2: Assume the first element is the smallest
smallest = numbers[0]

# Step 3: Compare each remaining element with the current minimum
for number in numbers[1:]:
    if number < smallest:
        smallest = number

# Step 4: Print the smallest number
print(f"The smallest number is: {smallest}")


###############################################################################
# Exercise 12
# Printing a pyramid with nested loops
###############################################################################
height = 5

# Step 1: Loop through numbers from 1 to height
for i in range(1, height + 1):
    
    # Step 2: Print spaces for alignment
    for j in range(height - i):
        print(" ", end="")
    
    # Step 3: Print asterisks to create the pyramid pattern
    for j in range(2*i - 1):
        print("*", end="")
    
    print()  # Move to the next line after each row


###############################################################################
# Exercise 13
# Computing the sum and average of a list
###############################################################################
numbers = [1, 2, 3, 4, 5]

# Step 1: Initialize a variable for the sum
sum_of_numbers = 0

# Step 2 & 3: Loop over each number and add to the cumulative sum
for number in numbers:
    sum_of_numbers += number

# Step 4: Calculate the average
average = sum_of_numbers / len(numbers)

# Print the results
print("Sum:", sum_of_numbers)
print("Average:", average)


###############################################################################
# Exercise 14
# Generating the multiplication table from 1 to 9
###############################################################################
# Outer loop iterating over the first factor
for i in range(1, 10):  # Starts from 1, ends at 9
    # Inner loop iterating over the second factor
    for j in range(1, 10):  # Starts from 1, ends at 9
        # Calculate the product of i and j
        product = i * j
        # Print the formatted multiplication statement
        print(f"{i} X {j} = {product}")


###############################################################################
# Exercise 15
# Exiting a loop with break
###############################################################################
# Step 1: Define a list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Step 2: Iterate through the list
for num in numbers:
    # Step 3: Check if the current number is greater than 5
    if num > 5:
        # Step 4: Break out of the loop
        break
    print(num)


###############################################################################
# Exercise 16
# Computing the average of user-entered numbers
###############################################################################
# Step 1: Initialize sum and counter
total = 0
count = 0
# Step 2: Create a loop to prompt user input
while True:
        # Prompt the user for input
        number = input("Enter a number (or 'done' to finish): ")
        # Step 3: Check if the user wants to end the input
        if number.lower() == "done":
            break
        # Step 4: Convert to float, add to sum, increment counter
        total += float(number)
        count += 1
# Step 5: Compute the average
if count != 0:
    average = total / count
    # Step 6: Display the average
    print(f"Average of the entered numbers is: {average:.2f}")
else:
    print("No numbers were entered.")


###############################################################################
# Exercise 17
# Output prediction for a filtered list comprehension
###############################################################################
nums = [1, 2, 3, 4, 5]
print([x * 2 for x in nums if x % 2 == 0])

# Expected output:
# [4, 8]


###############################################################################
# Exercise 18
# Output prediction for nested loops
###############################################################################
for i in range(2):
    for j in range(3):
        print(f"i={i}, j={j}")

# Expected output:
# i=0, j=0
# i=0, j=1
# i=0, j=2
# i=1, j=0
# i=1, j=1
# i=1, j=2


###############################################################################
# Exercise 19
# Output prediction for a countdown while loop
###############################################################################
x = 10
while x > 5:
    print(x)
    x -= 1

# Expected output:
# 10
# 9
# 8
# 7
# 6


###############################################################################
# Exercise 20
# Output prediction for a loop with break
###############################################################################
for i in range(1, 6):
    if i == 3:
        break
    print(i)

# Expected output:
# 1
# 2


###############################################################################
# Exercise 21
# Output prediction for the sorted() function
###############################################################################
numbers = [5, 3, 9, 1]
print(sorted(numbers))

# Expected output:
# [1, 3, 5, 9]


###############################################################################
# Exercise 22
# Output prediction for an if-elif-else statement
###############################################################################
x = 5
if x > 3:
    print("x is greater")
elif x < 3:
    print("x is smaller")
else:
    print("x is 3")

# Expected output:
# x is greater


###############################################################################
# Exercise 23
# Output prediction for a ternary expression
###############################################################################
age = 20
status = "Minor" if age < 18 else "Adult"
print(status)

# Expected output:
# Adult


###############################################################################
# Exercise 24
# Output prediction for a loop with continue
###############################################################################
my_list = [2, 4, 6, 8]
for i in my_list:
    if i == 6:
        continue
    print(i)

# Expected output:
# 2
# 4
# 8


###############################################################################
# Exercise 25
# Reversing a string with a loop
###############################################################################
# Ask the user to input a string
input_string = input("Please enter a string: ")

# Build the reversed string one character at a time
reversed_string = ""
for character in input_string:
    reversed_string = character + reversed_string

# Print the reversed string
print("The reversed string is:", reversed_string)
