"""Chapter 11 course scripts extracted from chapitre11.tex.

These scripts correspond to the in-chapter examples for
"Building Graphical Interfaces with tkinter".

Run one script block at a time by copying it into its own .py file,
or by using these sections as a reference when preparing the book assets.
"""


###############################################################################
# Script 1: lst:tkinter_first_window
# Creating a first window with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()

# Create a label widget attached to the main window
label = tk.Label(root, text="Hello, tkinter!")

# Place the label inside the window
label.pack()

# Start the event loop so that the window remains visible
root.mainloop()



###############################################################################
# Script 2: lst:tkinter_import_test
# Testing whether \texttt{\it \color{codeblue} tkinter} is available.
###############################################################################
# Test whether the tkinter module is available
import tkinter



###############################################################################
# Script 3: lst:tkinter_blank_window
# Creating a first blank window with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()

# Start the event loop so that the window remains open
root.mainloop()



###############################################################################
# Script 4: lst:tk_widget_label
# Displaying text with a \texttt{\it \color{codeblue} tkinter} label.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Label Example")

# Create a label to display a short message
label = tk.Label(root, text="Hello, tkinter!")
label.pack(padx=20, pady=20)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 5: lst:tk_widget_button
# Creating a button that triggers an action.
###############################################################################
import tkinter as tk

def on_button_click():
    # Display a message in the console when the button is clicked
    print("Button clicked!")

# Create the main application window
root = tk.Tk()
root.title("Button Example")

# Create a button and associate it with a callback function
button = tk.Button(root, text="Click Me", command=on_button_click)
button.pack(padx=20, pady=20)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 6: lst:tk_widget_entry
# Using an entry widget for single-line text input.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Entry Example")

# Create an entry widget for text input
entry = tk.Entry(root, width=30)
entry.pack(padx=20, pady=20)

# Insert a default text to guide the user
entry.insert(0, "Type something...")

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 7: lst:tk_widget_checkbutton
# Using checkbuttons for multiple independent selections.
###############################################################################
import tkinter as tk

def show_selections():
    # Collect and display all selected options
    selected = []
    for option, var in options.items():
        if var.get():
            selected.append(option)
    print("Selected options:", ", ".join(selected))

# Create the main application window
root = tk.Tk()
root.title("Checkbutton Example")

# Associate each option with a Boolean variable
options = {
    "Option A": tk.BooleanVar(),
    "Option B": tk.BooleanVar(),
    "Option C": tk.BooleanVar()
}

# Create one checkbutton for each option
for option, var in options.items():
    tk.Checkbutton(root, text=option, variable=var).pack(anchor="w", padx=20)

# Create a button to display the selected options
tk.Button(root, text="Show Selections", command=show_selections).pack(pady=10)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 8: lst:tk_widget_radiobutton
# Using radiobuttons for a mutually exclusive choice.
###############################################################################
import tkinter as tk

def show_choice():
    # Display the selected option in the console
    print("Selected option:", choice.get())

# Create the main application window
root = tk.Tk()
root.title("Radiobutton Example")

# Create a variable that stores the current selection
choice = tk.StringVar(value="A")

# Create radiobuttons linked to the same variable
tk.Radiobutton(root, text="Option A", variable=choice, value="A").pack(anchor="w", padx=20)
tk.Radiobutton(root, text="Option B", variable=choice, value="B").pack(anchor="w", padx=20)
tk.Radiobutton(root, text="Option C", variable=choice, value="C").pack(anchor="w", padx=20)

# Button used to display the selected option
tk.Button(root, text="Show Choice", command=show_choice).pack(pady=10)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 9: lst:tk_widget_scale
# Using a scale to select a numerical value.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Scale Example")

# Create a scale ranging from 0 to 100
scale = tk.Scale(root, from_=0, to=100, orient=tk.HORIZONTAL)
scale.pack(padx=20, pady=20)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 10: lst:tk_widget_text
# Creating a multi-line text widget.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Text Widget Example")

# Create a text widget with a fixed size
text_widget = tk.Text(root, height=10, width=40)
text_widget.pack(padx=20, pady=20)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 11: lst:tk_widget_scrollbar
# Adding a vertical scrollbar to a text widget.
###############################################################################
import tkinter as tk

def add_text():
    # Insert enough lines to make scrolling necessary
    for i in range(1, 21):
        text_widget.insert(tk.END, f"Sample text line {i}\n")

# Create the main application window
root = tk.Tk()
root.title("Scrollbar Example")

# Create a vertical scrollbar
scrollbar = tk.Scrollbar(root)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Create a text widget linked to the scrollbar
text_widget = tk.Text(root, wrap=tk.WORD, yscrollcommand=scrollbar.set)
text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Configure the scrollbar so that it controls the text widget
scrollbar.config(command=text_widget.yview)

# Add text to demonstrate scrolling
add_text()

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 12: lst:tk_pack_example
# Arranging widgets vertically with \texttt{\it \color{codeblue} pack()}.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Pack Layout Example")

# Create a label that introduces the interface
label = tk.Label(root, text="Enter your name:")
label.pack(pady=5)

# Create an entry widget for text input
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

# Create a button placed below the entry widget
button = tk.Button(root, text="Submit")
button.pack(pady=5)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 13: lst:tk_grid_example
# Creating a structured form with \texttt{\it \color{codeblue} grid()}.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Grid Layout Example")

# Create labels for the form fields
label_name = tk.Label(root, text="Name:")
label_age = tk.Label(root, text="Age:")

# Create entry widgets associated with the labels
entry_name = tk.Entry(root, width=25)
entry_age = tk.Entry(root, width=25)

# Place the labels and entry widgets in a grid
label_name.grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_name.grid(row=0, column=1, padx=5, pady=5)

label_age.grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_age.grid(row=1, column=1, padx=5, pady=5)

# Create and place a submit button below the form
button_submit = tk.Button(root, text="Submit")
button_submit.grid(row=2, column=0, columnspan=2, pady=10)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 14: lst:tk_place_example
# Positioning widgets with \texttt{\it \color{codeblue} place()}.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Place Layout Example")
root.geometry("300x180")

# Create the widgets
label = tk.Label(root, text="Username:")
entry = tk.Entry(root, width=20)
button = tk.Button(root, text="Login")

# Place the widgets at explicit coordinates
label.place(x=20, y=30)
entry.place(x=110, y=30)
button.place(x=110, y=80)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 15: lst:tk_event_button_binding
# Binding a mouse click event to a button in \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk

def on_button_click(event):
    # Update the label when the button is clicked
    status_label.config(text="The button has been clicked.")

# Create the main application window
root = tk.Tk()
root.title("Event Binding Example")

# Create an instruction label
instruction_label = tk.Label(root, text="Click the button below:")
instruction_label.pack(padx=20, pady=10)

# Create a button widget
button = tk.Button(root, text="Click Me")
button.pack(padx=20, pady=10)

# Create a label that will display the result of the event
status_label = tk.Label(root, text="No event has been triggered yet.")
status_label.pack(padx=20, pady=10)

# Bind the left mouse click event to the button
button.bind("<Button-1>", on_button_click)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 16: lst:tk_event_coordinates
# Using the event object to retrieve mouse coordinates in \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk

def show_coordinates(event):
    # Display the coordinates of the mouse click
    coordinates_label.config(text=f"Clicked at x = {event.x}, y = {event.y}")

    # Draw a small circle centered on the click position
    radius = 4
    canvas.create_oval(
        event.x - radius,
        event.y - radius,
        event.x + radius,
        event.y + radius
    )

# Create the main application window
root = tk.Tk()
root.title("Advanced Event Handling")

# Create a canvas on which the user can click
canvas = tk.Canvas(root, width=400, height=250, bg="white")
canvas.pack(padx=20, pady=10)

# Create a label that will display the coordinates
coordinates_label = tk.Label(root, text="Click inside the canvas.")
coordinates_label.pack(padx=20, pady=10)

# Bind the left mouse click event to the canvas
canvas.bind("<Button-1>", show_coordinates)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 17: lst:tk_calculator
# A basic calculator built with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk

# Store the first operand and the selected operation
first_number = None
operation = None

def append_character(character):
    # Add the pressed character to the current display
    current_text = display_var.get()
    display_var.set(current_text + character)

def clear_display():
    # Clear the display and reset the stored operation
    global first_number, operation
    display_var.set("")
    first_number = None
    operation = None

def set_operation(selected_operation):
    # Store the first number and the selected arithmetic operation
    global first_number, operation

    if display_var.get() == "":
        return

    first_number = float(display_var.get())
    operation = selected_operation
    display_var.set("")

def calculate_result():
    # Perform the requested arithmetic operation
    global first_number, operation

    if display_var.get() == "" or first_number is None or operation is None:
        return

    second_number = float(display_var.get())

    if operation == "+":
        result = first_number + second_number
    elif operation == "-":
        result = first_number - second_number
    elif operation == "*":
        result = first_number * second_number
    elif operation == "/":
        if second_number == 0:
            display_var.set("Error")
            first_number = None
            operation = None
            return
        result = first_number / second_number

    display_var.set(str(result))
    first_number = None
    operation = None

# Create the main application window
root = tk.Tk()
root.title("Simple Calculator")

# Create the display field
display_var = tk.StringVar()
display = tk.Entry(root, textvariable=display_var, justify="right", width=18, font=("Arial", 14))
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

# Define the calculator buttons and their positions
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
    ("=", 5, 0)
]

# Create and place each button in the grid
for text, row, column in buttons:
    if text.isdigit() or text == ".":
        button = tk.Button(
            root,
            text=text,
            width=6,
            height=2,
            command=lambda value=text: append_character(value)
        )
    elif text == "C":
        button = tk.Button(
            root,
            text=text,
            width=6,
            height=2,
            command=clear_display
        )
    elif text == "=":
        button = tk.Button(
            root,
            text=text,
            width=6,
            height=2,
            command=calculate_result
        )
        button.grid(row=row, column=column, columnspan=4, padx=5, pady=5, sticky="nsew")
        continue
    else:
        button = tk.Button(
            root,
            text=text,
            width=6,
            height=2,
            command=lambda value=text: set_operation(value)
        )

    button.grid(row=row, column=column, padx=5, pady=5, sticky="nsew")

# Make the layout expand more harmoniously
for i in range(6):
    root.grid_rowconfigure(i, weight=1)

for j in range(4):
    root.grid_columnconfigure(j, weight=1)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 18: lst:tk_canvas_widget
# Drawing shapes and text with a \texttt{\it \color{codeblue} tkinter} canvas.
###############################################################################
import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Canvas Example")

# Create a canvas that will serve as a drawing area
canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.pack(padx=20, pady=20)

# Draw an oval
canvas.create_oval(80, 60, 320, 240, fill="blue", outline="black")

# Draw a diagonal line across the oval
canvas.create_line(80, 60, 320, 240, fill="red", width=2)

# Add text at the center of the canvas
canvas.create_text(200, 150, text="Hello, Canvas!", fill="white")

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 19: lst:tk_menus_dialogs
# Creating menus and an informational dialog box with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk
from tkinter import messagebox

def show_about():
    # Display an informational dialog box
    messagebox.showinfo("About", "This is a sample tkinter application.")

# Create the main application window
root = tk.Tk()
root.title("Menus and Dialog Boxes")

# Create the menu bar
menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

# Create the File menu
file_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="Exit", command=root.quit)

# Create the Help menu
help_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Help", menu=help_menu)
help_menu.add_command(label="About", command=show_about)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Script 20: lst:tk_styling_ttk
# Applying a simple style to themed widgets with \texttt{\it \color{codeblue} ttk}.
###############################################################################
import tkinter as tk
from tkinter import ttk

# Create the main application window
root = tk.Tk()
root.title("Styling with ttk")

# Create a style object used to configure themed widgets
style = ttk.Style()
style.configure("TButton", foreground="red", font=("Arial", 12, "bold"))

# Create a themed label
label = ttk.Label(root, text="Styled Label")
label.grid(row=0, column=0, padx=10, pady=10)

# Create a themed button that uses the configured style
button = ttk.Button(root, text="Styled Button")
button.grid(row=1, column=0, padx=10, pady=10)

# Start the graphical event loop
root.mainloop()


