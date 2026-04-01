# Chapter 7 — All Python code listings
# Reconstructed from the latest chapitre7.tex
# Each script is kept in the order in which it appears in the chapter.

###############################################################################
# Section: Getting Started with matplotlib
# Subsection: Installing matplotlib
# Subsubsection: Installing matplotlib with Anaconda
# Script: Installing matplotlib with Anaconda
###############################################################################
# conda install matplotlib


###############################################################################
# Section: Getting Started with matplotlib
# Subsection: Installing matplotlib
# Subsubsection: Installing matplotlib with pip
# Script: Installing matplotlib with pip
###############################################################################
# pip install matplotlib


###############################################################################
# Section: Getting Started with matplotlib
# Subsection: Verifying the Installation
# Script: Verifying the installation of matplotlib
###############################################################################
import matplotlib

# Display the installed version of matplotlib
print(matplotlib.__version__)


###############################################################################
# Section: Getting Started with matplotlib
# Subsection: Creating a First Plot
# Script: Creating a first line plot with matplotlib
###############################################################################
import matplotlib.pyplot as plt

# Define the x-values
x = [0, 1, 2, 3, 4]

# Define the coefficients of the affine function y = ax + b
a = 1
b = 2

# Compute the corresponding y-values
y = [a * xi + b for xi in x]

# Plot the curve
plt.plot(x, y)

# Display the figure
plt.show()


###############################################################################
# Section: Understanding Plot Types
# Subsection: Line Plots
# Script: Creating a line plot
###############################################################################
import matplotlib.pyplot as plt

# Define the x-values
x = [1, 2, 3, 4, 5]

# Define the corresponding y-values
y = [2, 4, 6, 8, 10]

# Create the line plot
plt.plot(x, y)

# Add labels and a title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Line Plot Example')

# Display the figure
plt.show()


###############################################################################
# Section: Understanding Plot Types
# Subsection: Scatter Plots
# Script: Creating a scatter plot
###############################################################################
import matplotlib.pyplot as plt

# Define the x-values
x = [1, 2, 3, 4, 5]

# Define the corresponding y-values
y = [2, 4, 6, 8, 10]

# Create the scatter plot
plt.scatter(x, y)

# Add labels and a title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Scatter Plot Example')

# Display the figure
plt.show()


###############################################################################
# Section: Understanding Plot Types
# Subsection: Bar Charts
# Script: Creating a bar chart
###############################################################################
import matplotlib.pyplot as plt

# Define the categories
categories = ['A', 'B', 'C', 'D', 'E']

# Define the corresponding values
values = [15, 7, 12, 9, 14]

# Create the bar chart
plt.bar(categories, values)

# Add labels and a title
plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Bar Chart Example')

# Display the figure
plt.show()


###############################################################################
# Section: Understanding Plot Types
# Subsection: Histograms
# Script: Creating a histogram
###############################################################################
import matplotlib.pyplot as plt

# Define a sample of numerical data
data = [1, 2, 2, 3, 3, 3, 4, 4, 5, 5, 5, 5]

# Create the histogram with five bins
plt.hist(data, bins=5, edgecolor='black')

# Add labels and a title
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Histogram Example')

# Display the figure
plt.show()


###############################################################################
# Section: Understanding Plot Types
# Subsection: Pie Charts
# Script: Creating a pie chart
###############################################################################
import matplotlib.pyplot as plt

# Define the category labels
labels = ['A', 'B', 'C', 'D']

# Define the corresponding proportions
sizes = [20, 30, 25, 25]

# Create the pie chart
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)

# Force a circular aspect ratio
plt.axis('equal')

# Add a title
plt.title('Pie Chart Example')

# Display the figure
plt.show()


###############################################################################
# Section: Plotting Mathematical Functions
# Subsection: Linear Functions
# Script: Plotting a linear function
###############################################################################
import matplotlib.pyplot as plt

def linear_function(x):
    # Return the value of the linear function f(x) = 2x + 3
    return 2 * x + 3

# Generate x-values from -10 to 10
x_values = range(-10, 11)

# Compute the corresponding y-values
y_values = [linear_function(x) for x in x_values]

# Plot the function
plt.plot(x_values, y_values)

# Add labels and a title
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Linear Function')

# Display a grid
plt.grid(True)

# Show the figure
plt.show()


###############################################################################
# Section: Plotting Mathematical Functions
# Subsection: Quadratic Functions
# Script: Plotting a quadratic function
###############################################################################
import matplotlib.pyplot as plt

def quadratic_function(x):
    # Return the value of the quadratic function f(x) = x^2 - 5x + 6
    return x**2 - 5 * x + 6

# Generate x-values from -10 to 10
x_values = range(-10, 11)

# Compute the corresponding y-values
y_values = [quadratic_function(x) for x in x_values]

# Plot the function
plt.plot(x_values, y_values)

# Add labels and a title
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Quadratic Function')

# Display a grid
plt.grid(True)

# Show the figure
plt.show()


###############################################################################
# Section: Plotting Mathematical Functions
# Subsection: Trigonometric Functions
# Script: Plotting a trigonometric function
###############################################################################
import numpy as np
import matplotlib.pyplot as plt

# Generate 400 evenly spaced x-values from -2*pi to 2*pi
x_values = np.linspace(-2 * np.pi, 2 * np.pi, 400)

# Compute the sine of each x-value
y_values = np.sin(x_values)

# Plot the function
plt.plot(x_values, y_values)

# Add labels and a title
plt.xlabel('x (radians)')
plt.ylabel('sin(x)')
plt.title('Sine Function')

# Display a grid
plt.grid(True)

# Show the figure
plt.show()


###############################################################################
# Section: Plotting Mathematical Functions
# Subsection: Exponential Functions
# Script: Plotting an exponential function
###############################################################################
import numpy as np
import matplotlib.pyplot as plt

# Generate 400 evenly spaced x-values from -2 to 2
x_values = np.linspace(-2, 2, 400)

# Compute the exponential of each x-value
y_values = np.exp(x_values)

# Plot the function
plt.plot(x_values, y_values)

# Add labels and a title
plt.xlabel('x')
plt.ylabel('exp(x)')
plt.title('Exponential Function')

# Display a grid
plt.grid(True)

# Show the figure
plt.show()


###############################################################################
# Section: Plotting Mathematical Functions
# Subsection: Logarithmic Functions
# Script: Plotting a logarithmic function
###############################################################################
import numpy as np
import matplotlib.pyplot as plt

# Generate 400 evenly spaced positive x-values from 0.1 to 10
x_values = np.linspace(0.1, 10, 400)

# Compute the natural logarithm of each x-value
y_values = np.log(x_values)

# Plot the function
plt.plot(x_values, y_values)

# Add labels and a title
plt.xlabel('x')
plt.ylabel('log(x)')
plt.title('Logarithmic Function')

# Display a grid
plt.grid(True)

# Show the figure
plt.show()


###############################################################################
# Section: Customizing Plots
# Subsection: Setting Titles and Axis Labels
# Script: Adding a title and axis labels
###############################################################################
import matplotlib.pyplot as plt

# Define the data
x = [1, 2, 3, 4, 5]
y = [1, 4, 9, 16, 25]

# Create the plot
plt.figure(figsize=(8, 6))
plt.plot(x, y)

# Add a title and axis labels
plt.title('My First Plot', fontsize=16)
plt.xlabel('X-axis: Numbers', fontsize=14)
plt.ylabel('Y-axis: Squares', fontsize=14)

# Display the figure
plt.show()


###############################################################################
# Section: Customizing Plots
# Subsection: Changing Text Size
# Script: Changing text size in a plot
###############################################################################
import matplotlib.pyplot as plt

# Create a simple plot
plt.plot([1, 2, 3], [1, 4, 9])

# Customize the text size with the fontsize argument
plt.title('Quadratic Plot', fontsize=16)
plt.xlabel('Input', fontsize=14)
plt.ylabel('Square', fontsize=14)

# Display the figure
plt.show()


###############################################################################
# Section: Customizing Plots
# Subsection: Customizing Line Styles and Colors
# Script: Customizing line styles and colors
###############################################################################
import matplotlib.pyplot as plt

# Define the data
x = [1, 2, 3, 4, 5]
y1 = [1, 4, 9, 16, 25]
y2 = [2, 3, 4, 5, 6]

# Plot the first curve
plt.plot(x, y1, color='green', linestyle='-', linewidth=2)

# Plot the second curve
plt.plot(x, y2, color='orange', linestyle=':', linewidth=3)

# Add a title
plt.title('Custom Line Styles and Colors')

# Display the figure
plt.show()


###############################################################################
# Section: Customizing Plots
# Subsection: Adding Legends and Annotations
# Script: Adding legends and annotations
###############################################################################
import matplotlib.pyplot as plt

# Define the data
x = [1, 2, 3, 4, 5]
y1 = [1, 4, 9, 16, 25]
y2 = [2, 3, 4, 5, 6]

# Plot the curves with labels
plt.plot(x, y1, label='Square Numbers')
plt.plot(x, y2, label='Sequential Numbers')

# Add a legend
plt.legend(loc='upper left')

# Annotate a remarkable point
plt.annotate(
    'Peak',
    xy=(5, 25),
    xytext=(4, 20),
    arrowprops=dict(facecolor='black', shrink=0.05)
)

# Display the figure
plt.show()


###############################################################################
# Section: Customizing Plots
# Subsection: Adjusting Axis Limits and Grid Lines
# Script: Adjusting axis limits and grid lines
###############################################################################
import matplotlib.pyplot as plt

# Define the data
x = [1, 2, 3, 4, 5]
y = [1, 4, 9, 16, 25]

# Create the plot
plt.plot(x, y)

# Set the axis limits
plt.axis([0, 6, 0, 30])

# Add a grid
plt.grid(True)

# Display the figure
plt.show()


###############################################################################
# Section: Customizing Plots
# Subsection: Using Subplots for Multiple Charts
# Script: Using subplots for multiple charts
###############################################################################
import matplotlib.pyplot as plt

# Define the data
x = [1, 2, 3, 4, 5]
y1 = [1, 4, 9, 16, 25]
y2 = [2, 3, 4, 5, 6]

# Create a figure with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# First subplot
ax1.plot(x, y1)
ax1.set_title('Squares')

# Second subplot
ax2.plot(x, y2)
ax2.set_title('Sequential Numbers')

# Display the figure
plt.show()


###############################################################################
# Section: Advanced Plotting Techniques
# Subsection: Creating 3D Plots
# Script: Creating a 3D surface plot
###############################################################################
import matplotlib.pyplot as plt
import numpy as np

# Create a new figure
fig = plt.figure()

# Add a 3D axis to the figure
ax = fig.add_subplot(111, projection='3d')

# Generate x-values and y-values
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

# Create a grid of points in the xy-plane
x, y = np.meshgrid(x, y)

# Compute the corresponding z-values
z = x**2 - y**2

# Plot the surface
ax.plot_surface(x, y, z, cmap='viridis')

# Add axis labels
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')

# Display the figure
plt.show()


###############################################################################
# Section: Advanced Plotting Techniques
# Subsection: Interactive Plots with plotly
# Subsubsection: Animated Scatter Plot
# Script: Interactive animated scatter plot with plotly
###############################################################################
import plotly.express as px

# Load the Gapminder dataset
df = px.data.gapminder()

# Create an animated scatter plot
fig = px.scatter(
    df,
    x="gdpPercap",
    y="lifeExp",
    animation_frame="year",
    animation_group="country",
    size="pop",
    color="continent",
    hover_name="country",
    log_x=True,
    size_max=45,
    range_x=[100, 100000],
    range_y=[25, 90],
    labels={
        'gdpPercap': 'GDP per Capita',
        'lifeExp': 'Life Expectancy'
    }
)

# Improve the layout
fig.update_layout(
    title='Global Development Over Time',
    xaxis_title='GDP per Capita',
    yaxis_title='Life Expectancy'
)

# Display the figure
fig.show()

# Save the figure as an HTML file and open it in the web browser
fig.write_html("animated_scatter.html", auto_open=True)


###############################################################################
# Section: Advanced Plotting Techniques
# Subsection: Interactive Plots with plotly
# Subsubsection: Interactive Bar Chart
# Script: Interactive bar chart with plotly
###############################################################################
import plotly.express as px
import pandas as pd

# Define a simple dataset
data = {
    'Country': ['USA', 'Russia', 'Germany', 'UK', 'China',
                'France', 'Italy', 'Hungary', 'Australia', 'Sweden'],
    'Total Medals': [2827, 2049, 1805, 883, 608, 840, 701, 1135, 497, 652]
}

# Convert the dictionary into a DataFrame
df = pd.DataFrame(data)

# Create the interactive bar chart
fig = px.bar(
    df,
    x='Country',
    y='Total Medals',
    title='Historical Olympic Medals by Country',
    labels={'Total Medals': 'Total Olympic Medals'},
    color='Total Medals',
    color_continuous_scale=px.colors.sequential.Viridis
)

# Display the figure
fig.show()

# Save the figure as an HTML file and open it in the web browser
fig.write_html("interactive_bar_chart.html", auto_open=True)


###############################################################################
# Section: Advanced Plotting Techniques
# Subsection: Plotting Geospatial Data
# Script: Plotting geospatial data with geopandas
###############################################################################
import geodatasets
import geopandas as gpd
import matplotlib.pyplot as plt

# Load a sample world land dataset
world = gpd.read_file(geodatasets.get_path('naturalearth.land'))

# Plot the map
world.plot(color='lightgray', edgecolor='black')

# Display the figure
plt.show()


###############################################################################
# Section: Working with Real-World Data
# Subsection: Importing Data from a CSV File
# Script: Importing data from a CSV file
###############################################################################
import pandas as pd

# Load the CSV file into a DataFrame
df = pd.read_csv("student_scores.csv")

# Display the first rows of the table
print(df.head())


###############################################################################
# Section: Working with Real-World Data
# Subsection: Data Cleaning and Preparation
# Script: Checking for missing values
###############################################################################
# Count missing values in each column
missing_values = df.isnull().sum()

# Display the result
print("Missing values:\n", missing_values)


###############################################################################
# Section: Working with Real-World Data
# Subsection: Data Cleaning and Preparation
# Script: Removing duplicated rows
###############################################################################
# Remove duplicated rows from the DataFrame
df.drop_duplicates(inplace=True)


###############################################################################
# Section: Working with Real-World Data
# Subsection: Data Cleaning and Preparation
# Script: Converting score columns to numeric values
###############################################################################
# Convert score columns to numeric values
df['Math_Score'] = pd.to_numeric(df['Math_Score'], errors='coerce')
df['Science_Score'] = pd.to_numeric(df['Science_Score'], errors='coerce')
df['History_Score'] = pd.to_numeric(df['History_Score'], errors='coerce')


###############################################################################
# Section: Working with Real-World Data
# Subsection: Visualizing Student Scores by Subject
# Script: Plotting one student's scores by subject
###############################################################################
import matplotlib.pyplot as plt

# Select the row corresponding to John Doe
john_doe = df[df['Name'] == 'John Doe'].iloc[0]

# Define the categories and the corresponding values
subjects = ['Math_Score', 'Science_Score', 'History_Score']
scores = [john_doe['Math_Score'], john_doe['Science_Score'], john_doe['History_Score']]

# Create the bar chart
plt.bar(subjects, scores, color='blue')

# Add axis labels and a title
plt.xlabel('Subjects')
plt.ylabel('Scores')
plt.title("John Doe's Subject Scores")

# Set the vertical range
plt.ylim(0, 100)

# Display the figure
plt.show()


###############################################################################
# Section: Working with Real-World Data
# Subsection: Creating an Interactive Visualization
# Script: Creating an interactive scatter plot with plotly
###############################################################################
import plotly.express as px

# Create the interactive scatter plot
fig = px.scatter(
    df,
    x="Math_Score",
    y="Science_Score",
    color="Name",
    size="History_Score",
    hover_name="Name"
)

# Improve the layout
fig.update_layout(
    title='Student Exam Scores',
    xaxis_title='Math Score',
    yaxis_title='Science Score'
)

# Display the figure
fig.show()

# Save the figure as an HTML file and open it in the web browser
fig.write_html("interactive_student_scores.html", auto_open=True)
