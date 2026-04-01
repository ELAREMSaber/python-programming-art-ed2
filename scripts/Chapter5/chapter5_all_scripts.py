# Chapter 5 — All Python code listings
# Reconstructed from the latest chapitre5.tex
# Each script is kept in the order in which it appears in the chapter.

###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: math module
# Script: Displaying the contents of the math module
###############################################################################
import math

print(dir(math))


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: math module
# Script: Examples of functions from the math module
###############################################################################
import math

# Compute powers and roots
print(math.pow(2, 3))         # 8.0
print(math.sqrt(16))          # 4.0

# Evaluate trigonometric functions
print(math.sin(math.pi / 2))  # 1.0
print(math.cos(0))            # 1.0

# Compute a logarithm
print(math.log(10, 10))       # 1.0

# Round numbers upward or downward
print(math.ceil(4.2))         # 5
print(math.floor(4.8))        # 4


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: datetime module
# Script: Displaying the contents of the datetime module
###############################################################################
import datetime

print(dir(datetime))


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: datetime module
# Script: Examples of uses of the datetime module
###############################################################################
import datetime

# Get the current date and time
now = datetime.datetime.now()
print(now)  # Current local date and time

# Create a specific date
d = datetime.date(2023, 10, 5)

# Display the weekday number: Monday = 0, Sunday = 6
print(d.weekday())  # 3


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: random module
# Script: Displaying the contents of the random module
###############################################################################
import random

print(dir(random))


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: random module
# Script: Examples of uses of the random module
###############################################################################
import random

# Generate random numbers
print(random.random())         # Random float in [0.0, 1.0)
print(random.uniform(1, 10))   # Random float between 1 and 10
print(random.randint(1, 10))   # Random integer between 1 and 10

# Select elements at random
choices = ["apple", "banana", "cherry", "kiwi", "orange"]
print(random.choice(choices))    # One randomly selected element
print(random.sample(choices, 3)) # List of 3 distinct selected values

# Shuffle a list in place
my_list = [1, 2, 3, 4, 5]
random.shuffle(my_list)
print(my_list)  # Same elements in random order


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: cmath module
# Script: Examples of uses of the cmath module
###############################################################################
import cmath

# Define a complex number
z = 2 + 3j

# Display mathematical constants
print(cmath.pi)  # 3.141592653589793
print(cmath.e)   # 2.718281828459045

# Compute the exponential and the natural logarithm
print(cmath.exp(z))  # Complex exponential of z
print(cmath.log(z))  # Natural logarithm of z

# Evaluate trigonometric and hyperbolic functions
print(cmath.cos(z))   # Cosine of z
print(cmath.sinh(z))  # Hyperbolic sine of z

# Convert from rectangular form to polar form
modulus, argument = cmath.polar(z)
print(modulus)   # Modulus of z
print(argument)  # Argument of z in radians

# Convert back from polar form to rectangular form
print(cmath.rect(modulus, argument))  # (2+3j)


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: statistics module
# Script: Examples of uses of the statistics module
###############################################################################
import statistics

# Define a numerical data set
data = [2, 4, 4, 6, 8, 10, 10, 10, 12]

# Compute common statistical quantities
print(statistics.mean(data))      # 7.333333333333333
print(statistics.median(data))    # 8
print(statistics.mode(data))      # 10
print(statistics.stdev(data))     # Sample standard deviation: 3.4641016151377544
print(statistics.variance(data))  # Sample variance: 12


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: decimal module
# Script: A limitation of binary floating-point arithmetic
###############################################################################
print(0.1 + 0.1 + 0.1 == 0.3)


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: decimal module
# Script: Using the decimal module for exact decimal arithmetic
###############################################################################
from decimal import Decimal, getcontext

# Set the working precision
getcontext().prec = 10

# Perform exact decimal arithmetic
d1 = Decimal('0.1')
d2 = Decimal('0.1')
d3 = Decimal('0.1')

result = d1 + d2 + d3
print(result == Decimal('0.3'))  # True


###############################################################################
# Section: Exploring math, datetime, random, and other standard modules
# Subsection: fractions module
# Script: Examples of uses of the fractions module
###############################################################################
from fractions import Fraction

# Create fractions and perform arithmetic
f1 = Fraction(5, 16)
f2 = Fraction(3, 8)

result = f1 + f2
print("Sum of fractions:", result)              # 11/16
print("Decimal representation:", float(result)) # 0.6875


###############################################################################
# Section: File Handling with the os and sys Modules
# Subsection: os module
# Script: Examples of uses of the os module
###############################################################################
import os

# Display the current working directory
print(os.getcwd())

# List the files and directories in the current directory
print(os.listdir('.'))

# Create a new directory if it does not already exist
directory_name = 'example_directory'

if not os.path.exists(directory_name):
    os.mkdir(directory_name)
    print("Directory created.")
else:
    print("Directory already exists.")


###############################################################################
# Section: File Handling with the os and sys Modules
# Subsection: sys module
# Script: Examples of uses of the sys module
###############################################################################
import sys

# Display the name of the script and the command-line arguments
print(sys.argv)


###############################################################################
# Section: Data Persistence: Introducing pickle and shelve
# Subsection: pickle module
# Script: Saving and loading data with the pickle module
###############################################################################
import pickle

# Dictionary to be saved
data = {"name": "John", "age": 30, "city": "New York"}

# Save the dictionary to a binary file
with open("data.pkl", "wb") as file:
    pickle.dump(data, file)

# Load the dictionary from the file
with open("data.pkl", "rb") as file:
    loaded_data = pickle.load(file)

print(loaded_data)  # {'name': 'John', 'age': 30, 'city': 'New York'}


###############################################################################
# Section: Data Persistence: Introducing pickle and shelve
# Subsection: shelve module
# Script: Storing and retrieving data with the shelve module
###############################################################################
import shelve

# Store data in a shelve file
with shelve.open("data_shelve") as db:
    db["name"] = "Alice"
    db["age"] = 28

# Retrieve data from the shelve file
with shelve.open("data_shelve") as db:
    print(db["name"])  # Alice
    print(db["age"])   # 28


###############################################################################
# Section: Importing Modules and Libraries
# Subsection: The import statement: basic module importing
# Script: Basic use of the import statement
###############################################################################
import math

# Use a function from the imported module
print(math.sqrt(16))  # 4.0


###############################################################################
# Section: Importing Modules and Libraries
# Subsection: Module aliasing with import as
# Script: Importing a module with an alias
###############################################################################
import datetime as dt

# Access the current date and time through the alias
current_time = dt.datetime.now()
print(current_time)  # Current local date and time


###############################################################################
# Section: Importing Modules and Libraries
# Subsection: from import: selective importing
# Script: Selective importing from a module
###############################################################################
from math import sqrt

# Use the imported function directly
print(sqrt(25))  # 5.0


###############################################################################
# Section: Importing Modules and Libraries
# Subsection: Reloading modules with importlib
# Script: Reloading a module with importlib
###############################################################################
import importlib
import config  # Example of a custom module

# Reload the module after it has been modified
importlib.reload(config)


###############################################################################
# Section: Importing Modules and Libraries
# Subsection: Module Search Path: How Python Finds Modules
# Script: Displaying the module search path
###############################################################################
import sys

print(sys.path)  # List of directories searched during import


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Scientific Computing: An Introduction to numpy and scipy
# Subsubsection: numpy: Numerical Python
# Script: Basic examples of uses of numpy
###############################################################################
import numpy as np

# Create a numerical array
array = np.array([1, 2, 3, 4])

# Apply a function elementwise
squared_array = np.square(array)
print(squared_array)  # [ 1  4  9 16]

# Evaluate exponential and logarithmic functions elementwise
exp_array = np.exp(array)
log_array = np.log(array)

print(exp_array)  # Exponential values
print(log_array)  # Natural logarithms


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Scientific Computing: An Introduction to numpy and scipy
# Subsubsection: scipy: Scientific Python
# Script: Examples of uses of scipy
###############################################################################
from scipy.optimize import minimize
from scipy import integrate

# Define a quadratic function
def parabola(x):
    return x**2 + x + 2

# Approximate the minimum of the function
result = minimize(parabola, 0)
print(result.x)  # Approximate minimizer

# Compute a definite integral numerically
area, error = integrate.quad(lambda x: x**2, 0, 1)
print(area)  # Approximate value of the integral


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Symbolic Mathematics: Introduction to sympy
# Script: Basic examples of uses of sympy
###############################################################################
import sympy as sp

# Define symbolic variables
x, y = sp.symbols('x y')

# Define and simplify a symbolic expression
expr = x**2 + 2 * y / sp.sqrt(y)
simplified_expr = sp.simplify(expr)
print(simplified_expr)  # x**2 + 2*sqrt(y)

# Solve an equation symbolically
solution = sp.solve(x**2 - 4, x)
print(solution)  # [-2, 2]


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Data Visualization: Basics of matplotlib and seaborn
# Subsubsection: matplotlib: a fundamental plotting library
# Script: Creating a basic plot with matplotlib
###############################################################################
import matplotlib.pyplot as plt

# Define sample data
x = [1, 2, 3, 4, 5]
y = [1, 4, 9, 16, 25]

# Create the plot
plt.plot(x, y)
plt.title('A Simple Plot')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.grid(True)
plt.show()


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Data Visualization: Basics of matplotlib and seaborn
# Subsubsection: seaborn: statistical data visualization
# Script: Creating a histogram with seaborn
###############################################################################
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Generate a random data set
data = np.random.randn(1000)

# Create a histogram
sns.histplot(data, bins=30, kde=True, color='skyblue')
plt.title('Seaborn Histogram')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Machine Learning Primer: A Glimpse of scikit-learn
# Subsubsection: A Simple Classification Example with sklearn
# Script: A simple classification example with sklearn
###############################################################################
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Load the Iris data set
iris = datasets.load_iris()
X = iris.data
y = iris.target

# Split the data into a training set and a test set
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.5, random_state=0
)

# Create and train the classifier
model = KNeighborsClassifier()
model.fit(X_train, y_train)

# Predict the classes of the test data
predictions = model.predict(X_test)

# Evaluate the model
print(accuracy_score(y_test, predictions))  # Classification accuracy


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Web Scraping: Using beautifulsoup4 and requests
# Subsubsection: Introduction to requests
# Script: Retrieving a web page with requests
###############################################################################
import requests

url = 'https://www.example.com'
response = requests.get(url, timeout=10)
response.raise_for_status()
page_content = response.text


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Web Scraping: Using beautifulsoup4 and requests
# Subsubsection: Parsing HTML with beautifulsoup4
# Script: Extracting headings with beautifulsoup4
###############################################################################
from bs4 import BeautifulSoup

soup = BeautifulSoup(page_content, 'html.parser')

# Extract all level-2 headings
headers = soup.find_all('h2')

for header in headers:
    print(header.text)


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Web Scraping: Using beautifulsoup4 and requests
# Subsubsection: A Simple Web Scraper
# Script: A simple web scraping example
###############################################################################
import requests
from bs4 import BeautifulSoup

url = 'https://news.example.com'
response = requests.get(url, timeout=10)
response.raise_for_status()
soup = BeautifulSoup(response.text, 'html.parser')

# Assume that the titles are stored in h2 elements
news_titles = soup.find_all('h2')

for title in news_titles:
    print(title.text)


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Game Development: Creating Simple Games with pygame
# Subsubsection: A Simple Interactive Example with pygame
# Script: A simple animated example with pygame
###############################################################################
import pygame

# Initialize Pygame
pygame.init()

# Create the display window
width, height = 400, 300
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Simple Animation")

# Define the ball properties
ball_radius = 15
ball_pos = [width // 2, height // 2]
ball_dir = [1, 1]

# Main loop control variable
running = True

while running:
    # Process events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update the ball position
    ball_pos[0] += ball_dir[0]
    ball_pos[1] += ball_dir[1]

    # Reverse direction when the ball reaches a boundary
    if ball_pos[0] - ball_radius <= 0 or ball_pos[0] + ball_radius >= width:
        ball_dir[0] = -ball_dir[0]

    if ball_pos[1] - ball_radius <= 0 or ball_pos[1] + ball_radius >= height:
        ball_dir[1] = -ball_dir[1]

    # Draw the updated scene
    screen.fill((255, 255, 255))
    pygame.draw.circle(screen, (0, 0, 255), ball_pos, ball_radius)
    pygame.display.flip()

    # Slow down the animation slightly
    pygame.time.wait(10)

# Quit Pygame
pygame.quit()


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Database Operations: Introduction to sqlite3
# Subsubsection: Getting Started with sqlite3
# Script: Connecting to an SQLite database
###############################################################################
import sqlite3

# Connect to a database file
connection = sqlite3.connect('school.db')

# Close the connection when the work is finished
connection.close()


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Database Operations: Introduction to sqlite3
# Subsubsection: Creating Tables and Inserting Data
# Script: Creating a table and inserting data with sqlite3
###############################################################################
import sqlite3

connection = sqlite3.connect('school.db')
cursor = connection.cursor()

# Create a table if it does not already exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    grade INTEGER NOT NULL
)
''')

# Insert a student record
cursor.execute(
    "INSERT INTO students (name, grade) VALUES (?, ?)",
    ("Alice", 85)
)

# Save the changes and close the connection
connection.commit()
connection.close()


###############################################################################
# Section: Some Popular Python Libraries for School Projects
# Subsection: Database Operations: Introduction to sqlite3
# Subsubsection: Querying Data
# Script: Querying data from an SQLite database
###############################################################################
import sqlite3

connection = sqlite3.connect('school.db')
cursor = connection.cursor()

# Retrieve all students in grade 85
cursor.execute("SELECT * FROM students WHERE grade = ?", (85,))
students = cursor.fetchall()

for student in students:
    print(student)  # Example: (1, 'Alice', 85)

connection.close()
