# Chapter 5 — Solutions to exercises
# Reconstructed from the latest chapitre5.tex
# Each exercise block is preserved in chapter order.

###############################################################################
# Exercise 1
###############################################################################
import math

# Lengths of the two known sides
a = 5
b = 12

# Compute the hypotenuse
c = math.sqrt(a**2 + b**2)

print(c)  # 13.0


###############################################################################
# Exercise 2
###############################################################################
import math

def compute_area_of_circle(radius):
    """Return the area of a circle of given radius."""
    return math.pi * radius**2

# Example of use
radius = 5
area = compute_area_of_circle(radius)

print(area)  # 78.53981633974483


###############################################################################
# Exercise 3
###############################################################################
import datetime

def days_left_in_year():
    """Return the number of days remaining until December 31."""
    today = datetime.date.today()
    end_of_year = datetime.date(today.year, 12, 31)
    return (end_of_year - today).days

# Example of use
days_remaining = days_left_in_year()
print(days_remaining)  # Value depends on the current date


###############################################################################
# Exercise 4
###############################################################################
import datetime

# Example: birthday on January 1
birth_month = 1
birth_day = 1

today = datetime.date.today()
next_birthday = datetime.date(today.year, birth_month, birth_day)

# If the birthday has already passed this year, move to next year
if next_birthday < today:
    next_birthday = datetime.date(today.year + 1, birth_month, birth_day)

days_until_birthday = (next_birthday - today).days
print(days_until_birthday)  # Value depends on the current date


###############################################################################
# Exercise 5
###############################################################################
import datetime

# Get the current date and time
current_time = datetime.datetime.now()

# Add 100 days
future_time = current_time + datetime.timedelta(days=100)

print(future_time)  # Value depends on the moment of execution


###############################################################################
# Exercise 6
###############################################################################
from fractions import Fraction

# Define two fractions
f1 = Fraction(1, 3)
f2 = Fraction(2, 5)

# Perform arithmetic operations
add_result = f1 + f2
subtract_result = f1 - f2
multiply_result = f1 * f2
divide_result = f1 / f2

print(add_result)       # 11/15
print(subtract_result)  # -1/15
print(multiply_result)  # 2/15
print(divide_result)    # 5/6


###############################################################################
# Exercise 7
###############################################################################
import random

def roll_die(sides):
    """Return the result of a die roll."""
    return random.randint(1, sides)

# Simulate the two dice rolls
six_sided_roll = roll_die(6)
twenty_sided_roll = roll_die(20)

print(six_sided_roll)      # Integer between 1 and 6
print(twenty_sided_roll)   # Integer between 1 and 20


###############################################################################
# Exercise 8
###############################################################################
import pickle

address_book = {}

def save_contacts(filename):
    """Save the address book to a file."""
    with open(filename, "wb") as file:
        pickle.dump(address_book, file)

def load_contacts(filename):
    """Load the address book from a file."""
    global address_book
    with open(filename, "rb") as file:
        address_book = pickle.load(file)

def add_contact(name, phone, email):
    """Add a contact to the address book."""
    address_book[name] = {"phone": phone, "email": email}

def get_contact(name):
    """Return the contact associated with a name."""
    return address_book.get(name)

# Example of use
add_contact("Alice", "123-456-7890", "alice@example.com")
save_contacts("contacts.pkl")
load_contacts("contacts.pkl")
print(get_contact("Alice"))  # {'phone': '123-456-7890', 'email': 'alice@example.com'}


###############################################################################
# Exercise 9
###############################################################################
import numpy as np

def create_chessboard(size=8):
    """Return a chessboard pattern as a NumPy array."""
    pattern = np.array([[0, 1], [1, 0]])
    return np.tile(pattern, (size // 2, size // 2))

chessboard = create_chessboard()
print(chessboard)


###############################################################################
# Exercise 10
###############################################################################
import matplotlib.pyplot as plt

# Sample data
months = [
    "September", "October", "November", "December",
    "January", "February", "March", "April", "May", "June"
]
grades = [85, 88, 84, 90, 87, 89, 91, 93, 92, 94]

# Create the line chart
plt.figure(figsize=(10, 6))
plt.plot(months, grades, marker='o')
plt.title("Student's Grades During the School Year")
plt.xlabel("Month")
plt.ylabel("Grades (%)")
plt.xticks(rotation=45)
plt.ylim(0, 100)
plt.grid(True)
plt.tight_layout()
plt.show()


###############################################################################
# Exercise 11
###############################################################################
import matplotlib.pyplot as plt
import numpy as np

# Read the coefficients
a = float(input("Enter the value of a: "))
b = float(input("Enter the value of b: "))
c = float(input("Enter the value of c: "))

# Generate x-values and compute the corresponding y-values
x = np.linspace(-10, 10, 400)
y = a * x**2 + b * x + c

# Create the graph
plt.figure()
plt.plot(x, y)
plt.title(f"Plot of the function y = {a}x^2 + {b}x + {c}")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.axhline(0, linewidth=0.5)
plt.axvline(0, linewidth=0.5)
plt.show()


###############################################################################
# Exercise 12
###############################################################################
import numpy as np

# Generate a random data set
data = np.random.randint(1, 100, size=50)

# Compute basic statistics
mean = np.mean(data)
median = np.median(data)
standard_deviation = np.std(data)

print(mean)                # Mean of the data set
print(median)              # Median of the data set
print(standard_deviation)  # Standard deviation of the data set


###############################################################################
# Exercise 13
###############################################################################
from decimal import Decimal, getcontext

# Set a suitable precision
getcontext().prec = 10

# Define the principal, the rate, and the duration
principal = Decimal('1000.00')
rate = Decimal('0.05')
years = 3

# Compute the final amount
amount = principal * (Decimal('1.00') + rate) ** years

print(amount)  # 1157.62500


###############################################################################
# Exercise 14
###############################################################################
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import make_blobs

# Generate a synthetic data set with two classes
X, y = make_blobs(n_samples=100, centers=2, random_state=6)

# Create and train the classifier
model = LogisticRegression()
model.fit(X, y)

# Define a grid covering the data domain
x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
xx, yy = np.meshgrid(
    np.arange(x_min, x_max, 0.1),
    np.arange(y_min, y_max, 0.1)
)

# Predict the class of each point of the grid
Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)

# Display the classification regions and the original data
plt.contourf(xx, yy, Z, alpha=0.4)
plt.scatter(X[:, 0], X[:, 1], c=y, s=20, edgecolor='k')
plt.title("Logistic Regression Decision Boundary")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()


###############################################################################
# Exercise 15
###############################################################################
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Load the California housing data set
housing = fetch_california_housing()

# Split the data into a training set and a test set
X_train, X_test, y_train, y_test = train_test_split(
    housing.data, housing.target, test_size=0.25, random_state=42
)

# Create and train the regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict the target values on the test set
predictions = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, predictions)

print(housing.feature_names)  # Names of the input variables
print(mse)                    # Mean squared error on the test set


###############################################################################
# Exercise 16
###############################################################################
import requests
from bs4 import BeautifulSoup

# Define the URL of the page
url = "http://books.toscrape.com/"

# Retrieve the page
response = requests.get(url, timeout=10)
response.raise_for_status()
response.encoding = "utf-8"

# Parse the HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Extract the book entries
books = soup.find_all("article", class_="product_pod")

for book in books:
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text
    availability = book.find("p", class_="instock availability").text.strip()

    print(title)
    print(price)
    print(availability)
    print()


###############################################################################
# Exercise 17
###############################################################################
import requests

# Define the URL of the endpoint
url = "https://httpbin.org/user-agent"

# Send the HTTP GET request
response = requests.get(url, timeout=10)
response.raise_for_status()

# Parse the JSON response
user_agent_info = response.json()

# Display the user-agent string
print(user_agent_info["user-agent"])  # Example: python-requests/...


###############################################################################
# Exercise 18
###############################################################################
import sqlite3

# Connect to the database file
connection = sqlite3.connect("school.db")
cursor = connection.cursor()

# Create the students table if it does not already exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    grade INTEGER NOT NULL
)
""")

# Remove previous records if the script is run again
cursor.execute("DELETE FROM students")

# Insert a few student records
students_data = [
    ("Alice", 85),
    ("Bob", 90),
    ("Charlie", 78)
]
cursor.executemany("INSERT INTO students (name, grade) VALUES (?, ?)", students_data)

# Save the changes and close the connection
connection.commit()
connection.close()


###############################################################################
# Exercise 19
###############################################################################
import sqlite3

# Connect to the database file
connection = sqlite3.connect("school.db")
cursor = connection.cursor()

# Retrieve all students whose grade is greater than 80
cursor.execute("SELECT name, grade FROM students WHERE grade > 80")

for name, grade in cursor.fetchall():
    print(name, grade)  # Example: Bob 90

# Close the connection
connection.close()


###############################################################################
# Exercise 20
###############################################################################
import sqlite3

# Connect to the database file
connection = sqlite3.connect("school.db")
cursor = connection.cursor()

# Update Alice's grade
cursor.execute("UPDATE students SET grade = ? WHERE name = ?", (95, "Alice"))

# Delete Bob's record
cursor.execute("DELETE FROM students WHERE name = ?", ("Bob",))

# Save the changes and close the connection
connection.commit()
connection.close()


###############################################################################
# Exercise 21
###############################################################################
import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Create the display window
screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Catch the Falling Apples")

# Define colors
white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)

# Create a clock to control the frame rate
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Define the basket properties
basket_width, basket_height = 100, 20
basket_x = (screen_width - basket_width) // 2
basket_y = screen_height - basket_height - 10
basket_speed = 10

# Define the apple properties
apple_width, apple_height = 20, 20
apple_x = random.randint(0, screen_width - apple_width)
apple_y = 0
apple_fall_speed = 5

# Initialize the score
score = 0

# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move the basket with the keyboard
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and basket_x > 0:
        basket_x -= basket_speed
    if keys[pygame.K_RIGHT] and basket_x < screen_width - basket_width:
        basket_x += basket_speed

    # Update the apple position
    apple_y += apple_fall_speed

    # Check whether the apple reaches the basket
    if apple_y + apple_height >= basket_y:
        if basket_x <= apple_x <= basket_x + basket_width - apple_width:
            score += 1
            apple_y = 0
            apple_x = random.randint(0, screen_width - apple_width)

    # Reset the apple if it reaches the bottom of the screen
    if apple_y >= screen_height:
        apple_y = 0
        apple_x = random.randint(0, screen_width - apple_width)

    # Draw the updated scene
    screen.fill(white)
    pygame.draw.rect(screen, red, (basket_x, basket_y, basket_width, basket_height))
    pygame.draw.rect(screen, red, (apple_x, apple_y, apple_width, apple_height))

    # Display the current score
    score_text = font.render(f"Score: {score}", True, black)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

    # Limit the frame rate
    clock.tick(30)
