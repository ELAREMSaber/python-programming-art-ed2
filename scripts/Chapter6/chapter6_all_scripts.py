# Chapter 6 — All Python code listings
# Generated from chapitre6.tex on 2026-03-27.
#
# Notes:
# - The code snippets are preserved in the order of the chapter.
# - These examples are independent demonstrations, not one single program.
# - Some examples intentionally raise exceptions or use illustrative paths.
# - External files or directories may be required for certain snippets.

###############################################################################
# Listing 1
# Section: Introduction to File Handling
# Subsection: File Handling in Python
# Caption: Basic file operations in Python
# Label: lst:basic_file_operations
###############################################################################
# Write text to a file
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello, World!")

# Read the content of the file
with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)

###############################################################################
# Listing 2
# Section: Working with FilesFile!handling
# Subsection: Reading from Files
# Subsubsection: Reading the Entire File
# Caption: Reading the entire file example.txt
# Label: lst:read_entire_file
###############################################################################
with open("path/to/your/example.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)

###############################################################################
# Listing 3
# Section: Working with FilesFile!handling
# Subsection: Reading from Files
# Subsubsection: Reading Line by Line
# Caption: Reading example.txt line by line
# Label: lst:read_line_by_line
###############################################################################
with open("path/to/your/example.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line, end="")

###############################################################################
# Listing 4
# Section: Working with FilesFile!handling
# Subsection: Reading from Files
# Subsubsection: Reading Lines into a List
# Caption: Reading the lines of example.txt into a list
# Label: lst:readlines_example
###############################################################################
with open("path/to/your/example.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# Print the first line
print(lines[0])

###############################################################################
# Listing 5
# Section: Working with FilesFile!handling
# Subsection: Writing to Files
# Subsubsection: Overwriting Content
# Caption: Overwriting the content of example.txt
# Label: lst:overwrite_file
###############################################################################
# Open the file in write mode
with open("path/to/your/example.txt", "w", encoding="utf-8") as file:
    file.write("A new text has been written to the file.")

###############################################################################
# Listing 6
# Section: Working with FilesFile!handling
# Subsection: Writing to Files
# Subsubsection: Appending to Files
# Caption: Appending text to example.txt
# Label: lst:append_file
###############################################################################
# Open the file in append mode
with open("path/to/your/example.txt", "a", encoding="utf-8") as file:
    file.write("\nAdditional text has been appended.")

###############################################################################
# Listing 7
# Section: Working with FilesFile!handling
# Subsection: Writing to Files
# Subsubsection: Reading, Modifying, and Writing Again
# Caption: Reading, modifying, and rewriting a file
# Label: lst:modify_rewrite_file
###############################################################################
# Read the original content
with open("path/to/your/example.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# Add a new line
lines.append("This line has been added.\n")

# Write the updated content back to the file
with open("path/to/your/example.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)

###############################################################################
# Listing 8
# Section: Working with FilesFile!handling
# Subsection: Handling Excel Files
# Subsubsection: Reading Excel Files
# Caption: Reading an Excel file with pandas
# Label: lst:read_excel_pandas
###############################################################################
import pandas as pd

# Load the Excel file into a DataFrame
df = pd.read_excel("path/to/your/example.xlsx")

# Display the first rows
print(df.head())

###############################################################################
# Listing 9
# Section: Working with FilesFile!handling
# Subsection: Handling Excel Files
# Subsubsection: Reading Excel Files
# Caption: Accessing a worksheet with openpyxl
# Label: lst:read_excel_openpyxl
###############################################################################
from openpyxl import load_workbook

# Load the workbook and select a worksheet
wb = load_workbook("path/to/your/example.xlsx")
sheet = wb["Sheet1"]

# Read the value of a specific cell
cell_value = sheet["A1"].value
print(cell_value)

###############################################################################
# Listing 10
# Section: Working with FilesFile!handling
# Subsection: Handling Excel Files
# Subsubsection: Writing to Excel Files
# Caption: Writing an Excel file with pandas
# Label: lst:write_excel_pandas
###############################################################################
import pandas as pd

# Create a small DataFrame
df = pd.DataFrame({
    "Name": ["Alice", "Bob"],
    "Score": [88, 92]
})

# Save the DataFrame to an Excel file
df.to_excel("path/to/your/output.xlsx", index=False)

###############################################################################
# Listing 11
# Section: Working with FilesFile!handling
# Subsection: Handling Excel Files
# Subsubsection: Writing to Excel Files
# Caption: Formatting an Excel file with openpyxl
# Label: lst:write_excel_openpyxl
###############################################################################
from openpyxl import Workbook
from openpyxl.styles import Font

# Create a new workbook
wb = Workbook()
sheet = wb.active

# Write data and apply formatting
sheet["A1"] = "Hello World"
sheet["A1"].font = Font(bold=True, color="FF0000")

# Save the workbook
wb.save("path/to/your/formatted_output.xlsx")

###############################################################################
# Listing 12
# Section: Working with FilesFile!handling
# Subsection: Handling Files with Multiple Columns and Rows
# Caption: Reading a CSV file in Python
# Label: lst:read_csv_file
###############################################################################
import csv

# Open the CSV file in read mode
with open("path/to/your/data.csv", "r", encoding="utf-8", newline="") as file:
    csv_reader = csv.reader(file)

    # Skip the header row
    next(csv_reader)

    # Process each data row
    for row in csv_reader:
        print(row)

###############################################################################
# Listing 13
# Section: File Paths and Directories
# Subsection: Manipulating Directories
# Caption: Directory manipulation in Python
# Label: lst:directory_manipulation
###############################################################################
import os  # Import the os module to interact with the operating system

# Change the current working directory
os.chdir("/path/to/directory")

# Get and print the current working directory
current_directory = os.getcwd()
print("Current directory:", current_directory)

# List and print the contents of the current directory
contents = os.listdir(".")
print("Directory contents:", contents)

###############################################################################
# Listing 14
# Section: File Paths and Directories
# Subsection: Checking File Existence
# Caption: Checking whether a path exists
# Label: lst:check_file_existence
###############################################################################
import os

# Verify whether a file or directory exists
file_path = "/path/to/your/file.txt"

if os.path.exists(file_path):
    print("The path exists.")
else:
    print("The path does not exist.")

###############################################################################
# Listing 15
# Section: Exception Handling
# Subsection: What is an Exception?
# Caption: A division by zero raises an exception
# Label: lst:zero_division_exception
###############################################################################
x = 10
y = 0
print(x / y)  # Raises a ZeroDivisionError

###############################################################################
# Listing 16
# Section: Exception Handling
# Subsection: Handling Exceptions with try-except
# Caption: Handling a ZeroDivisionError with try-except
# Label: lst:try_except_zero_division
###############################################################################
x = 10
y = 0

try:
    print(x / y)
except ZeroDivisionError:
    print("Cannot divide by zero.")

###############################################################################
# Listing 17
# Section: Exception Handling
# Subsection: Catching Multiple Exceptions
# Caption: Catching several exception types
# Label: lst:multiple_exceptions
###############################################################################
def process_value(value):
    try:
        number = int(value)          # May raise ValueError
        result = 10 / number         # May raise ZeroDivisionError
        print(result)

    except (ValueError, ZeroDivisionError) as error:
        print(f"Caught an exception: {error}")

process_value("3.14")
process_value("0")
process_value("2")

###############################################################################
# Listing 18
# Section: Exception Handling
# Subsection: The else and finally Blocks in Exception Handling
# Caption: Using else and finally
# Label: lst:else_finally_exception
###############################################################################
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print(f"The result is {result}")
finally:
    print("The 'finally' block is executed.")

###############################################################################
# Listing 19
# Section: Exception Handling
# Subsection: Raising Exceptions
# Caption: Raising a ValueError
# Label: lst:raise_value_error
###############################################################################
age = -5

if age < 0:
    raise ValueError("Age cannot be negative.")

###############################################################################
# Listing 20
# Section: Exception Handling
# Subsection: Common Exceptions in Python
# Subsubsection: ZeroDivisionError
# Caption: Example of ZeroDivisionError
# Label: lst:zerodivisionerror_example
###############################################################################
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Division by zero is not allowed.")

###############################################################################
# Listing 21
# Section: Exception Handling
# Subsection: Common Exceptions in Python
# Subsubsection: TypeError
# Caption: Example of TypeError
# Label: lst:typeerror_example
###############################################################################
try:
    len(5)
except TypeError:
    print("This operation cannot be applied to an integer.")

###############################################################################
# Listing 22
# Section: Exception Handling
# Subsection: Common Exceptions in Python
# Subsubsection: ValueError
# Caption: Example of ValueError
# Label: lst:valueerror_example
###############################################################################
try:
    int("Python")
except ValueError:
    print("The string cannot be converted to an integer.")

###############################################################################
# Listing 23
# Section: Exception Handling
# Subsection: Common Exceptions in Python
# Subsubsection: IndexError
# Caption: Example of IndexError
# Label: lst:indexerror_example
###############################################################################
try:
    values = [1, 2, 3]
    print(values[3])
except IndexError:
    print("The index is out of range.")

###############################################################################
# Listing 24
# Section: Exception Handling
# Subsection: Common Exceptions in Python
# Subsubsection: KeyError
# Caption: Example of KeyError
# Label: lst:keyerror_example
###############################################################################
try:
    data = {"a": 1, "b": 2}
    print(data["c"])
except KeyError:
    print("The key does not exist in the dictionary.")

###############################################################################
# Listing 25
# Section: Common File-Related Errors
# Subsection: FileNotFoundError
# Caption: Handling a FileNotFoundError
# Label: lst:filenotfounderror
###############################################################################
try:
    with open("missing_file.txt", "r", encoding="utf-8") as file:
        content = file.read()
except FileNotFoundError:
    print("The file could not be found.")

###############################################################################
# Listing 26
# Section: Common File-Related Errors
# Subsection: PermissionError
# Caption: Handling a PermissionError
# Label: lst:permissionerror
###############################################################################
try:
    with open("protected_file.txt", "w", encoding="utf-8") as file:
        file.write("New content")
except PermissionError:
    print("Access to the file was denied.")

###############################################################################
# Listing 27
# Section: Common File-Related Errors
# Subsection: IsADirectoryError
# Caption: Handling an IsADirectoryError
# Label: lst:isadirectoryerror
###############################################################################
try:
    with open("example_directory", "r", encoding="utf-8") as file:
        content = file.read()
except IsADirectoryError:
    print("The specified path refers to a directory, not to a file.")

###############################################################################
# Listing 28
# Section: Practical Applications
# Subsection: Creating a Log File
# Caption: Creating a log file
# Label: lst:create_log_file
###############################################################################
import datetime

def log_message(message, log_file="app.log"):
    with open(log_file, "a", encoding="utf-8") as file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} - {message}\n")

log_message("Application started")
log_message("An error occurred")

###############################################################################
# Listing 29
# Section: Practical Applications
# Subsection: Reading and Writing Configurations
# Caption: Reading and writing a configuration file in JSON format
# Label: lst:json_configuration
###############################################################################
import json

# Configuration data
config = {
    "theme": "dark",
    "font": "Arial",
    "font_size": 12
}

# Write the configuration to a file
with open("config.json", "w", encoding="utf-8") as file:
    json.dump(config, file, indent=4)

# Read the configuration from the file
with open("config.json", "r", encoding="utf-8") as file:
    loaded_config = json.load(file)

print("Theme:", loaded_config["theme"])

###############################################################################
# Listing 30
# Section: Practical Applications
# Subsection: Backup Systems
# Caption: Creating a simple backup copy of a file
# Label: lst:backup_file
###############################################################################
import shutil

def backup_file(original, backup_directory):
    shutil.copy(original, backup_directory)

backup_file("important_document.txt", "backups/")

