"""A scientific calculator built with \texttt{\it \color{codeblue} tkinter} and elementary scientific functions"""

import tkinter as tk
import math

# Create the main application window.
root = tk.Tk()
root.title("Scientific Calculator")

# Create the display used for expressions and results.
entry = tk.Entry(root, width=28, borderwidth=5, font=("Arial", 16), justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

def append_symbol(symbol):
    """
    Insert a digit or an operator at the end of the current expression.
    """
    current_expression = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current_expression + symbol)

def clear_display():
    """
    Clear the contents of the display.
    """
    entry.delete(0, tk.END)

def evaluate_expression():
    """
    Evaluate the arithmetic expression currently shown in the display.

    The built-in function eval() is used here only as a pedagogical
    simplification. The evaluation is performed in a restricted environment
    with built-ins disabled. In a more robust application, user input should
    be validated explicitly or processed with a dedicated parser.
    """
    expression = entry.get()
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def apply_scientific_function(function_name):
    """
    Apply a scientific function to the current value in the display.

    Trigonometric functions interpret the input value in degrees in order
    to keep the program accessible to beginners.
    """
    try:
        value = float(entry.get())

        if function_name == "sin":
            result = math.sin(math.radians(value))
        elif function_name == "cos":
            result = math.cos(math.radians(value))
        elif function_name == "tan":
            result = math.tan(math.radians(value))
        elif function_name == "log":
            result = math.log(value)
        elif function_name == "sqrt":
            result = math.sqrt(value)
        elif function_name == "exp":
            result = math.exp(value)
        else:
            raise ValueError("Unknown function")

        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Define the buttons for digits and basic arithmetic operations.
standard_buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("+", 4, 2), ("=", 4, 3),
    ("C", 5, 0)
]

for text, row, column in standard_buttons:
    if text == "=":
        button = tk.Button(root, text=text, width=8, height=2, command=evaluate_expression)
    elif text == "C":
        button = tk.Button(root, text=text, width=8, height=2, command=clear_display)
    else:
        button = tk.Button(
            root,
            text=text,
            width=8,
            height=2,
            command=lambda symbol=text: append_symbol(symbol)
        )
    button.grid(row=row, column=column, padx=3, pady=3)

# Define the buttons for scientific functions.
scientific_buttons = [
    ("sin", 5, 1), ("cos", 5, 2), ("tan", 5, 3),
    ("log", 6, 1), ("sqrt", 6, 2), ("exp", 6, 3)
]

for text, row, column in scientific_buttons:
    button = tk.Button(
        root,
        text=text,
        width=8,
        height=2,
        command=lambda name=text: apply_scientific_function(name)
    )
    button.grid(row=row, column=column, padx=3, pady=3)

# Launch the graphical application.
root.mainloop()
