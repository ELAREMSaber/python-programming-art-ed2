# Chapter 7 — Solutions to exercises
# Reconstructed from the latest chapitre7.tex
# Each exercise block is preserved in chapter order.

###############################################################################
# Exercise 1
###############################################################################
import matplotlib.pyplot as plt
import numpy as np

# Generate regularly spaced x-values from -10 to 10
x = np.linspace(-10, 10, 100)

# Compute the corresponding values of y = x^2
y = x**2

# Plot the curve
plt.plot(x, y)

# Label the axes
plt.xlabel("X")
plt.ylabel("Y")

# Add a title
plt.title("Basic Line Plot")

# Display the figure
plt.show()


###############################################################################
# Exercise 2
###############################################################################
import matplotlib.pyplot as plt
import numpy as np

# Generate 100 x-values between -10 and 10
x = np.linspace(-10, 10, 100)

# Compute the corresponding values for the two functions
y1 = x
y2 = x**2

# Plot the first function
plt.plot(x, y1, label='y = x', color='blue', linestyle='-')

# Plot the second function
plt.plot(x, y2, label='y = x^2', color='red', linestyle='--')

# Add a legend
plt.legend()

# Label the axes
plt.xlabel('X')
plt.ylabel('Y')

# Add a title
plt.title('Multi-Line Plot')

# Display the figure
plt.show()


###############################################################################
# Exercise 3
###############################################################################
import matplotlib.pyplot as plt

# Define the student names and their mathematics scores
students = ['Alice', 'Bob', 'Charlie', 'Diana', 'Ethan']
math_scores = [78, 82, 89, 94, 85]

# Create the bar chart
plt.bar(students, math_scores, color='skyblue')

# Label the axes
plt.xlabel('Students')
plt.ylabel('Math Scores')

# Add a title
plt.title('Math Performance')

# Display the figure
plt.show()


###############################################################################
# Exercise 4
###############################################################################
import matplotlib.pyplot as plt

# Define the student names
students = ['Alice', 'Bob', 'Charlie', 'Diana', 'Ethan']

# Define the mathematics and science scores
math_scores = [78, 82, 89, 94, 85]
science_scores = [80, 85, 78, 90, 88]

# Create the scatter plot
plt.scatter(math_scores, science_scores, color='green')

# Annotate each point with the student's name
for i in range(len(students)):
    plt.annotate(students[i], (math_scores[i] - 2, science_scores[i] + 0.5))

# Define axis limits with a margin
plt.xlim(min(math_scores) - 5, max(math_scores) + 3)
plt.ylim(min(science_scores) - 2, max(science_scores) + 2)

# Label the axes
plt.xlabel('Math Scores')
plt.ylabel('Science Scores')

# Add a title
plt.title('Math vs. Science Scores')

# Display a grid
plt.grid(True)

# Display the figure
plt.show()


###############################################################################
# Exercise 5
###############################################################################
import matplotlib.pyplot as plt
import numpy as np

# Generate 100 x-values from -2*pi to 2*pi
x = np.linspace(-2 * np.pi, 2 * np.pi, 100)

# Compute the corresponding y-values for y = sin(x)
y = np.sin(x)

# Create the plot with a dashed green line and diamond-shaped markers
plt.plot(x, y, color='green', linestyle='--', marker='D')

# Add grid lines
plt.grid(True)

# Label the axes
plt.xlabel('X')
plt.ylabel('Y')

# Add a title
plt.title('Sine Function')

# Display the figure
plt.show()


###############################################################################
# Exercise 6
###############################################################################
import matplotlib.pyplot as plt

# Define the exam scores
scores = [72, 88, 95, 70, 83, 85, 94, 100, 78, 84]

# Create the histogram with five bins
plt.hist(scores, bins=5, edgecolor='black')

# Label the axes
plt.xlabel('Scores')
plt.ylabel('Frequency')

# Add a title
plt.title('Distribution of Exam Scores')

# Display the figure
plt.show()


###############################################################################
# Exercise 7
###############################################################################
import matplotlib.pyplot as plt

# Define the participation categories and their proportions
labels = ['Excellent', 'Good', 'Average', 'Below Average']
sizes = [40, 30, 20, 10]

# Create the pie chart
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)

# Add a title
plt.title('Classroom Participation')

# Ensure that the pie chart is drawn as a circle
plt.axis('equal')

# Display the figure
plt.show()
