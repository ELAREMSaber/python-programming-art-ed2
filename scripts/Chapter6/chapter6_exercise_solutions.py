# Chapter 6 — Solutions to exercises
# Generated from chapitre6.tex on 2026-03-27.
#
# Notes:
# - The code snippets are preserved in the order of the chapter.
# - These examples are independent demonstrations, not one single program.
# - Some examples intentionally raise exceptions or use illustrative paths.
# - External files or directories may be required for certain snippets.

###############################################################################
# Exercise 1
# Group: Basic File Operations
# Caption: Reading and displaying the contents of data.txt
# Label: lst:solution_read_data_file
###############################################################################
# Open the file in read mode
with open("data.txt", "r", encoding="utf-8") as file:
    # Read the entire content of the file
    content = file.read()

# Display the content
print(content)

###############################################################################
# Exercise 2
# Group: Basic File Operations
# Caption: Counting the number of words in data.txt
# Label: lst:solution_count_words
###############################################################################
# Open the file in read mode
with open("data.txt", "r", encoding="utf-8") as file:
    # Read the entire content of the file
    content = file.read()

# Split the text into words and count them
words = content.split()
print(f"Number of words: {len(words)}")

###############################################################################
# Exercise 3
# Group: Basic File Operations
# Caption: Writing user information to user_details.txt
# Label: lst:solution_write_user_details
###############################################################################
# Ask the user for personal information
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Write the information to the file
with open("user_details.txt", "w", encoding="utf-8") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")

###############################################################################
# Exercise 4
# Group: Basic File Operations
# Caption: Appending hobbies to user_details.txt
# Label: lst:solution_append_hobbies
###############################################################################
# Ask the user to enter hobbies separated by commas
hobbies = [hobby.strip() for hobby in input("Enter at least three hobbies, separated by commas: ").split(",") if hobby.strip()]

# Check that at least three hobbies were entered
if len(hobbies) < 3:
    print("Please enter at least three hobbies.")
else:
    # Append the hobbies to the existing file
    with open("user_details.txt", "a", encoding="utf-8") as file:
        file.write("\nHobbies:\n")
        for hobby in hobbies:
            file.write(f"- {hobby}\n")

###############################################################################
# Exercise 5
# Group: Advanced File Operations
# Caption: Writing to and reading from the same file
# Label: lst:solution_write_read_same_file
###############################################################################
# Open the file in read-and-write mode
with open("example.txt", "w+", encoding="utf-8") as file:
    # Write text to the file
    file.write("This is some sample text.")

    # Move the cursor back to the beginning of the file
    file.seek(0)

    # Read and display the content
    print(file.read())

###############################################################################
# Exercise 6
# Group: Advanced File Operations
# Caption: Listing all .txt files in the current directory
# Label: lst:solution_list_txt_files
###############################################################################
import os

# Build a list of all files ending with .txt
txt_files = [filename for filename in os.listdir() if filename.endswith(".txt")]

# Display the result
print(txt_files)

###############################################################################
# Exercise 7
# Group: Advanced File Operations
# Caption: Moving data.txt into the directory data_files
# Label: lst:solution_move_data_file
###############################################################################
import os
import shutil

# Create the directory if it does not already exist
if not os.path.exists("data_files"):
    os.makedirs("data_files")

# Move the file into the new directory
shutil.move("data.txt", os.path.join("data_files", "data.txt"))

###############################################################################
# Exercise 8
# Group: Advanced File Operations
# Caption: Checking whether notes.txt exists and creating it if necessary
# Label: lst:solution_create_notes_file
###############################################################################
import os

# Create the file only if it does not already exist
if not os.path.isfile("notes.txt"):
    with open("notes.txt", "w", encoding="utf-8") as file:
        pass

###############################################################################
# Exercise 9
# Group: Advanced File Operations
# Caption: Adding a product column to the file data.txt
# Label: lst:solution_add_product_column
###############################################################################
# Define the file path
file_path = "data.txt"

# Read the content of the file
with open(file_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

# Process the header
header = lines[0].strip() + ",Product\n"
processed_lines = [header]

# Process each data row
for line in lines[1:]:
    # Split the line into two values
    number1, number2 = line.strip().split(",")

    # Compute the product
    product = int(number1) * int(number2)

    # Build the updated row
    processed_line = f"{number1},{number2},{product}\n"
    processed_lines.append(processed_line)

# Write the updated content back to the file
with open(file_path, "w", encoding="utf-8") as file:
    file.writelines(processed_lines)

print("The file has been updated with the product column.")

###############################################################################
# Exercise 10
# Group: Exception Handling
# Caption: Handling a missing file
# Label: lst:solution_handle_missing_file
###############################################################################
try:
    with open("non_existent_file.txt", "r", encoding="utf-8") as file:
        content = file.read()
except FileNotFoundError:
    print("The file you are trying to read does not exist.")

###############################################################################
# Exercise 11
# Group: Exception Handling
# Caption: Handling an invalid write operation on a read-only file
# Label: lst:solution_write_read_only_file
###############################################################################
import io

try:
    with open("example.txt", "r", encoding="utf-8") as file:
        file.write("Trying to write to a read-only file.")
except io.UnsupportedOperation:
    print("The file was opened in read-only mode, so writing is not allowed.")

###############################################################################
# Exercise 12
# Group: Exception Handling
# Caption: Handling division by zero in a simple calculator
# Label: lst:solution_division_calculator
###############################################################################
num1 = float(input("Enter the numerator: "))
num2 = float(input("Enter the denominator: "))

try:
    result = num1 / num2
    print(f"The result is: {result}")
except ZeroDivisionError:
    print("You cannot divide by zero.")

###############################################################################
# Exercise 13
# Group: Exception Handling
# Caption: Using try-except-else to count the number of lines in a file
# Label: lst:solution_try_except_else_lines
###############################################################################
try:
    with open("example.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
except FileNotFoundError:
    print("The file does not exist.")
else:
    print(f"The file has {len(lines)} lines.")

###############################################################################
# Exercise 14
# Group: Exception Handling
# Caption: Raising a custom exception for an invalid operation
# Label: lst:solution_custom_exception
###############################################################################
class InvalidOperationError(Exception):
    pass

number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))
operation = input("Enter an operation (add/sub/mul/div): ")

if operation == "add":
    print(number1 + number2)
elif operation == "sub":
    print(number1 - number2)
elif operation == "mul":
    print(number1 * number2)
elif operation == "div":
    print(number1 / number2)
else:
    raise InvalidOperationError("The requested operation is not valid.")

###############################################################################
# Exercise 15
# Group: Common File-Related Errors
# Caption: Handling an IsADirectoryError
# Label: lst:solution_is_a_directory_error
###############################################################################
import os

# Create a directory for the demonstration
os.makedirs("example_directory", exist_ok=True)

try:
    with open("example_directory", "r", encoding="utf-8") as file:
        content = file.read()
except IsADirectoryError:
    print("The path you are trying to open is a directory, not a file.")

###############################################################################
# Exercise 16
# Group: Common File-Related Errors
# Caption: Handling a FileNotFoundError when deleting a file
# Label: lst:solution_delete_missing_file
###############################################################################
import os

try:
    os.remove("non_existent_file.txt")
except FileNotFoundError:
    print("The file you are trying to delete does not exist.")

###############################################################################
# Exercise 17
# Group: Common File-Related Errors
# Caption: Handling a PermissionError on a read-only file
# Label: lst:solution_readonly_file
###############################################################################
import os

# Create the file and write initial content
with open("readonly.txt", "w", encoding="utf-8") as file:
    file.write("This is a read-only file.")

# Change the file permissions to read-only
os.chmod("readonly.txt", 0o444)

# Try to append new content to the file
try:
    with open("readonly.txt", "a", encoding="utf-8") as file:
        file.write("Trying to write to a read-only file.")
except PermissionError:
    print("You do not have permission to write to this file.")

###############################################################################
# Exercise 18
# Group: Practical Applications
# Caption: Writing a timestamped message to a log file
# Label: lst:solution_log_message
###############################################################################
import datetime

def log_message(message, log_file="log.txt"):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as file:
        file.write(f"{timestamp} - {message}\n")

log_message("This is a log message.")

###############################################################################
# Exercise 19
# Group: Practical Applications
# Caption: Reading and modifying a JSON configuration file
# Label: lst:solution_modify_json_config
###############################################################################
import json

# Create a default configuration file
config = {
    "resolution": "1920x1080",
    "volume": 75
}

with open("game_config.json", "w", encoding="utf-8") as file:
    json.dump(config, file, indent=4)

# Define a function to modify one setting
def change_setting(setting_name, new_value, config_file="game_config.json"):
    with open(config_file, "r", encoding="utf-8") as file:
        config = json.load(file)

    config[setting_name] = new_value

    with open(config_file, "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)

change_setting("volume", 80)

###############################################################################
# Exercise 20
# Group: Practical Applications
# Caption: Creating a backup of a directory
# Label: lst:solution_backup_directory
###############################################################################
import os
import shutil

def backup_directory(src_directory, dest_directory="backup"):
    # Remove the previous backup if it already exists
    if os.path.exists(dest_directory):
        shutil.rmtree(dest_directory)

    # Copy the entire directory tree
    shutil.copytree(src_directory, dest_directory)

backup_directory("source_directory")

