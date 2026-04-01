"""Chapter 11 exercise solutions extracted from chapitre11.tex.

These scripts correspond to the solved exercises for
"Building Graphical Interfaces with tkinter".

Run one solution block at a time by copying it into its own .py file,
or use this file as a consolidated source for the chapter assets.
"""


###############################################################################
# Exercise 1
# Label: lst:tk_ex01
# Python solution to Exercise \ref{ex:tk_01}: drawing a five-pointed star with line segments.
###############################################################################
import tkinter as tk

def draw_line(canvas, x1, y1, x2, y2):
    # Draw a line segment between two points on the canvas
    canvas.create_line(x1, y1, x2, y2, width=2)

# Create the main application window
root = tk.Tk()
root.title("Drawing with Lines")

# Create the canvas on which the star will be drawn
canvas = tk.Canvas(root, bg="white", width=400, height=400)
canvas.pack(pady=20)

# Define the five vertices of the star in drawing order
star_points = [
    (200, 80),
    (250, 280),
    (90, 150),
    (310, 150),
    (150, 280)
]

# Draw the star by connecting each point to the next one
for i in range(len(star_points)):
    x1, y1 = star_points[i]
    x2, y2 = star_points[(i + 1) % len(star_points)]
    draw_line(canvas, x1, y1, x2, y2)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Exercise 2
# Label: lst:tk_ex02
# Python solution to Exercise \ref{ex:tk_02}: constructing composite shapes from line segments.
###############################################################################
import tkinter as tk

def draw_line(canvas, x1, y1, x2, y2):
    # Draw a line segment between two points on the canvas
    canvas.create_line(x1, y1, x2, y2, width=2)

def draw_rectangle(canvas, top_left, bottom_right):
    # Draw a rectangle by combining four line segments
    x1, y1 = top_left
    x2, y2 = bottom_right

    draw_line(canvas, x1, y1, x2, y1)  # Top side
    draw_line(canvas, x2, y1, x2, y2)  # Right side
    draw_line(canvas, x2, y2, x1, y2)  # Bottom side
    draw_line(canvas, x1, y2, x1, y1)  # Left side

def draw_triangle(canvas, vertex1, vertex2, vertex3):
    # Draw a triangle by connecting its three vertices
    draw_line(canvas, *vertex1, *vertex2)
    draw_line(canvas, *vertex2, *vertex3)
    draw_line(canvas, *vertex3, *vertex1)

def draw_motif(canvas, x, y):
    # Draw a simple house-like motif starting from the point (x, y)

    # Draw the rectangular base
    draw_rectangle(canvas, (x, y), (x + 100, y + 60))

    # Draw the triangular roof
    draw_triangle(canvas, (x, y), (x + 50, y - 40), (x + 100, y))

# Create the main application window
root = tk.Tk()
root.title("Building Advanced Shapes from Lines")

# Create the canvas on which the shapes will be drawn
canvas = tk.Canvas(root, bg="white", width=500, height=500)
canvas.pack(pady=20)

# Test the rectangle function
draw_rectangle(canvas, (60, 80), (220, 180))

# Test the triangle function
draw_triangle(canvas, (280, 180), (360, 60), (440, 180))

# Test the motif function
draw_motif(canvas, 180, 320)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Exercise 3
# Label: lst:tk_ex03
# Python solution to Exercise \ref{ex:tk_03}: an international-to-U.S. unit converter with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk
from tkinter import ttk

def update_units(event=None):
    # Update the available units according to the selected measurement type
    conversion_type = combo_type.get()

    if conversion_type == "Length":
        combo_unit["values"] = ["Meters", "Kilometers"]
    elif conversion_type == "Weight":
        combo_unit["values"] = ["Kilograms"]
    elif conversion_type == "Volume":
        combo_unit["values"] = ["Liters"]
    elif conversion_type == "Temperature":
        combo_unit["values"] = ["Celsius"]
    else:
        combo_unit["values"] = []

    # Clear the current unit selection when the category changes
    combo_unit.set("")

def convert_units():
    # Read and validate the numerical value entered by the user
    try:
        value = float(entry_value.get())
    except ValueError:
        label_result.config(text="Please enter a valid numerical value.")
        return

    conversion_type = combo_type.get()
    unit = combo_unit.get()

    # Check that the user selected both a category and a unit
    if conversion_type == "":
        label_result.config(text="Please select a measurement type.")
        return

    if unit == "":
        label_result.config(text="Please select a unit.")
        return

    # Prevent negative values for physical quantities that must remain non-negative
    if conversion_type in ["Length", "Weight", "Volume"] and value < 0:
        label_result.config(text="Please enter a non-negative value.")
        return

    # Perform the requested conversion
    if conversion_type == "Length":
        if unit == "Meters":
            result = value * 39.37
            label_result.config(
                text=f"{value:.2f} meters = {result:.2f} inches"
            )
        elif unit == "Kilometers":
            result = value * 0.621371
            label_result.config(
                text=f"{value:.2f} kilometers = {result:.2f} miles"
            )

    elif conversion_type == "Weight":
        result = value * 2.20462
        label_result.config(
            text=f"{value:.2f} kilograms = {result:.2f} pounds"
        )

    elif conversion_type == "Volume":
        result = value * 0.264172
        label_result.config(
            text=f"{value:.2f} liters = {result:.2f} gallons"
        )

    elif conversion_type == "Temperature":
        result = (value * 9 / 5) + 32
        label_result.config(
            text=f"{value:.2f} degrees Celsius = {result:.2f} degrees Fahrenheit"
        )

# Create the main application window
root = tk.Tk()
root.title("Unit Converter")
root.geometry("420x320")

# Create the main frame to organize the widgets
main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill="both", expand=True)

# Measurement type selection
label_type = ttk.Label(main_frame, text="Select measurement type:")
label_type.pack(anchor="w", pady=5)

combo_type = ttk.Combobox(
    main_frame,
    values=["Length", "Weight", "Volume", "Temperature"],
    state="readonly"
)
combo_type.pack(fill="x", pady=5)
combo_type.bind("<<ComboboxSelected>>", update_units)

# Unit selection
label_unit = ttk.Label(main_frame, text="Select unit:")
label_unit.pack(anchor="w", pady=5)

combo_unit = ttk.Combobox(main_frame, state="readonly")
combo_unit.pack(fill="x", pady=5)

# Value entry
label_entry = ttk.Label(main_frame, text="Enter value:")
label_entry.pack(anchor="w", pady=5)

entry_value = ttk.Entry(main_frame)
entry_value.pack(fill="x", pady=5)

# Conversion button
button_convert = ttk.Button(main_frame, text="Convert", command=convert_units)
button_convert.pack(pady=15)

# Result display
label_result = ttk.Label(
    main_frame,
    text="The converted value will appear here.",
    wraplength=360
)
label_result.pack(pady=10)

# Start the graphical event loop
root.mainloop()



###############################################################################
# Exercise 4
# Label: lst:tk_ex04
# Python solution to Exercise \ref{ex:tk_04}: a personal diary application with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import os

class DiaryApp:
    def __init__(self, root):
        # Store the main window and configure its title
        self.root = root
        self.root.title("Personal Diary Application")

        # Dictionary used to associate displayed dates with file names
        self.entry_files = {}

        # Create the main text area for writing and viewing diary entries
        self.diary_text = tk.Text(self.root, width=60, height=20)
        self.diary_text.grid(row=0, column=0, padx=10, pady=10)

        # Create the button used to save the current entry
        self.save_button = tk.Button(
            self.root,
            text="Save Entry",
            command=self.save_entry
        )
        self.save_button.grid(row=1, column=0, pady=10)

        # Create the listbox that displays the dates of saved entries
        self.entries_listbox = tk.Listbox(self.root, width=30, height=20)
        self.entries_listbox.grid(row=0, column=1, padx=10, pady=10, sticky="ns")

        # Create a vertical scrollbar linked to the listbox
        self.scrollbar = tk.Scrollbar(
            self.root,
            orient="vertical",
            command=self.entries_listbox.yview
        )
        self.scrollbar.grid(row=0, column=2, pady=10, sticky="ns")

        # Link the listbox to the scrollbar
        self.entries_listbox.config(yscrollcommand=self.scrollbar.set)

        # Bind the selection event so that clicking an entry loads its content
        self.entries_listbox.bind("<<ListboxSelect>>", self.load_entry)

        # Load the existing diary entries when the application starts
        self.load_entries()

    def save_entry(self):
        # Read the content currently written in the text area
        content = self.diary_text.get("1.0", "end-1c").strip()

        # Prevent empty entries from being saved
        if not content:
            messagebox.showwarning("Warning", "Cannot save an empty entry.")
            return

        # Create a file name based on the current date and time, including microseconds
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")
        filename = f"entry_{timestamp}.txt"

        # Save the content to the file
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)

        # Refresh the displayed list of entries
        self.load_entries()

        # Clear the text area after saving
        self.diary_text.delete("1.0", "end")

        # Inform the user that the entry has been saved
        messagebox.showinfo("Information", "Diary entry saved successfully.")

    def load_entries(self):
        # Find all saved diary files in the current directory
        files = [file for file in os.listdir() if file.startswith("entry_") and file.endswith(".txt")]

        # Clear the listbox and the dictionary before rebuilding them
        self.entries_listbox.delete(0, "end")
        self.entry_files.clear()

        # Sort the files from newest to oldest
        for filename in sorted(files, reverse=True):
            timestamp = filename[len("entry_"):-len(".txt")]
            entry_date = datetime.strptime(timestamp, "%Y%m%d%H%M%S%f")
            formatted_date = entry_date.strftime("%B %d, %Y at %H:%M:%S")

            # Store the correspondence between the displayed date and the file name
            self.entry_files[formatted_date] = filename

            # Insert the formatted date into the listbox
            self.entries_listbox.insert("end", formatted_date)

    def load_entry(self, event):
        # Check that an item is actually selected
        if not self.entries_listbox.curselection():
            return

        # Recover the displayed date and the corresponding file name
        selected_label = self.entries_listbox.get(self.entries_listbox.curselection()[0])
        filename = self.entry_files[selected_label]

        # Read the selected diary entry from the file
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        # Display the content in the text area
        self.diary_text.delete("1.0", "end")
        self.diary_text.insert("end", content)

# Create the main application window
root = tk.Tk()

# Create and run the diary application
app = DiaryApp(root)
root.mainloop()



###############################################################################
# Exercise 5
# Label: lst:tk_ex05
# Python solution to Exercise \ref{ex:tk_05}: a currency converter with fixed exchange rates.
###############################################################################
import tkinter as tk
from tkinter import ttk

class CurrencyConverter:
    def __init__(self, root):
        # Store the main application window
        self.root = root
        self.root.title("Currency Converter")
        self.root.geometry("380x260")

        # Define fixed exchange rates for the supported currencies
        self.exchange_rates = {
            "USD": {"USD": 1.00, "EUR": 0.85, "GBP": 0.75, "JPY": 110.00},
            "EUR": {"USD": 1.18, "EUR": 1.00, "GBP": 0.88, "JPY": 130.00},
            "GBP": {"USD": 1.33, "EUR": 1.14, "GBP": 1.00, "JPY": 148.00},
            "JPY": {"USD": 0.0091, "EUR": 0.0077, "GBP": 0.0067, "JPY": 1.00}
        }

        # Create a frame to organize the interface more clearly
        main_frame = ttk.Frame(root, padding=15)
        main_frame.pack(fill="both", expand=True)

        # Create the amount label and entry field
        self.amount_label = ttk.Label(main_frame, text="Amount:")
        self.amount_label.grid(row=0, column=0, padx=8, pady=8, sticky="w")

        self.amount_entry = ttk.Entry(main_frame)
        self.amount_entry.grid(row=0, column=1, padx=8, pady=8, sticky="ew")

        # Create the source currency selection
        self.from_currency_label = ttk.Label(main_frame, text="From currency:")
        self.from_currency_label.grid(row=1, column=0, padx=8, pady=8, sticky="w")

        self.from_currency = ttk.Combobox(
            main_frame,
            values=list(self.exchange_rates.keys()),
            state="readonly"
        )
        self.from_currency.grid(row=1, column=1, padx=8, pady=8, sticky="ew")

        # Create the destination currency selection
        self.to_currency_label = ttk.Label(main_frame, text="To currency:")
        self.to_currency_label.grid(row=2, column=0, padx=8, pady=8, sticky="w")

        self.to_currency = ttk.Combobox(
            main_frame,
            values=list(self.exchange_rates.keys()),
            state="readonly"
        )
        self.to_currency.grid(row=2, column=1, padx=8, pady=8, sticky="ew")

        # Create the conversion button
        self.convert_button = ttk.Button(
            main_frame,
            text="Convert",
            command=self.convert
        )
        self.convert_button.grid(row=3, column=0, columnspan=2, pady=12)

        # Create the label used to display the result
        self.result_var = tk.StringVar(value="The converted amount will appear here.")
        self.result_label = ttk.Label(
            main_frame,
            textvariable=self.result_var,
            wraplength=300
        )
        self.result_label.grid(row=4, column=0, columnspan=2, pady=10)

        # Set default selections
        self.from_currency.set("USD")
        self.to_currency.set("EUR")

        # Allow the second column to expand more naturally
        main_frame.columnconfigure(1, weight=1)

    def convert(self):
        # Read and validate the amount entered by the user
        try:
            amount = float(self.amount_entry.get())
        except ValueError:
            self.result_var.set("Please enter a valid numerical amount.")
            return

        # Reject negative amounts
        if amount < 0:
            self.result_var.set("Please enter a non-negative amount.")
            return

        # Recover the selected currencies
        from_cur = self.from_currency.get()
        to_cur = self.to_currency.get()

        # Compute the converted amount
        conversion_rate = self.exchange_rates[from_cur][to_cur]
        converted_amount = amount * conversion_rate

        # Display the result
        self.result_var.set(
            f"{amount:.2f} {from_cur} = {converted_amount:.2f} {to_cur}"
        )

# Create the main application window
root = tk.Tk()

# Create and run the currency converter
app = CurrencyConverter(root)
root.mainloop()



###############################################################################
# Exercise 6
# Label: lst:tk_ex06
# Python solution to Exercise \ref{ex:tk_06}: a simple to-do list application with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk
from tkinter import messagebox, ttk

class TodoApp:
    def __init__(self, root):
        # Store the main application window
        self.root = root
        self.root.title("To-Do List Application")
        self.root.geometry("520x320")

        # Create the entry field used to type a new task
        self.task_entry = ttk.Entry(root, width=40)
        self.task_entry.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

        # Create the main action buttons
        self.add_button = ttk.Button(root, text="Add Task", command=self.add_task)
        self.add_button.grid(row=0, column=1, padx=10, pady=10)

        self.complete_button = ttk.Button(
            root,
            text="Mark as Complete",
            command=self.mark_complete
        )
        self.complete_button.grid(row=1, column=1, padx=10, pady=5)

        self.remove_button = ttk.Button(
            root,
            text="Remove Task",
            command=self.remove_task
        )
        self.remove_button.grid(row=2, column=1, padx=10, pady=5)

        self.clear_button = ttk.Button(
            root,
            text="Clear All",
            command=self.clear_all
        )
        self.clear_button.grid(row=3, column=1, padx=10, pady=5)

        # Create the listbox that stores and displays the tasks
        self.tasks_listbox = tk.Listbox(root, width=50, height=15)
        self.tasks_listbox.grid(row=1, column=0, rowspan=4, padx=10, pady=10, sticky="nsew")

        # Allow the main list area to expand more naturally
        root.columnconfigure(0, weight=1)
        root.rowconfigure(4, weight=1)

    def add_task(self):
        # Read the task entered by the user
        task = self.task_entry.get().strip()

        # Insert the task only if it is not empty
        if task:
            self.tasks_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a task.")

    def mark_complete(self):
        # Recover the index of the selected task
        selection = self.tasks_listbox.curselection()

        if not selection:
            messagebox.showwarning("Warning", "Please select a task to mark as complete.")
            return

        index = selection[0]
        task = self.tasks_listbox.get(index)

        # Avoid duplicating the completion mark
        if not task.startswith("[Done] "):
            updated_task = "[Done] " + task
            self.tasks_listbox.delete(index)
            self.tasks_listbox.insert(index, updated_task)
            self.tasks_listbox.itemconfig(index, {"bg": "light green"})

    def remove_task(self):
        # Recover the index of the selected task
        selection = self.tasks_listbox.curselection()

        if not selection:
            messagebox.showwarning("Warning", "Please select a task to remove.")
            return

        index = selection[0]
        self.tasks_listbox.delete(index)

    def clear_all(self):
        # Remove all tasks from the list
        self.tasks_listbox.delete(0, tk.END)

# Create the main application window
root = tk.Tk()

# Create and run the to-do list application
app = TodoApp(root)
root.mainloop()



###############################################################################
# Exercise 8
# Label: lst:tk_ex08
# Python solution to Exercise \ref{ex:tk_08}: a high school task manager with editable tasks.
###############################################################################
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class TaskManager:
    def __init__(self, root):
        # Store the main application window
        self.root = root
        self.root.title("High School Task Manager")
        self.root.geometry("850x460")

        # Keep track of the currently selected task
        self.selected_item = None

        # Create a main frame to organize the interface
        main_frame = ttk.Frame(root, padding=12)
        main_frame.pack(fill="both", expand=True)

        # Task name
        ttk.Label(main_frame, text="Task Name:").grid(row=0, column=0, padx=8, pady=6, sticky="w")
        self.task_name_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.task_name_var, width=35).grid(
            row=0, column=1, padx=8, pady=6, sticky="ew"
        )

        # Due date
        ttk.Label(main_frame, text="Due Date (DD/MM/YYYY):").grid(row=1, column=0, padx=8, pady=6, sticky="w")
        self.due_date_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.due_date_var, width=35).grid(
            row=1, column=1, padx=8, pady=6, sticky="ew"
        )

        # Subject
        ttk.Label(main_frame, text="Subject:").grid(row=2, column=0, padx=8, pady=6, sticky="w")
        subjects = ["Math", "Science", "History", "Language", "Physical Education"]
        self.subject_var = tk.StringVar()
        self.subject_box = ttk.Combobox(
            main_frame,
            textvariable=self.subject_var,
            values=subjects,
            state="readonly",
            width=33
        )
        self.subject_box.grid(row=2, column=1, padx=8, pady=6, sticky="ew")

        # Description
        ttk.Label(main_frame, text="Description:").grid(row=3, column=0, padx=8, pady=6, sticky="nw")
        self.description_text = tk.Text(main_frame, width=35, height=6)
        self.description_text.grid(row=3, column=1, padx=8, pady=6, sticky="ew")

        # Buttons
        ttk.Button(main_frame, text="Add Task", command=self.add_task).grid(
            row=4, column=0, padx=8, pady=10, sticky="ew"
        )
        ttk.Button(main_frame, text="Update Task", command=self.update_task).grid(
            row=4, column=1, padx=8, pady=10, sticky="ew"
        )
        ttk.Button(main_frame, text="Remove Task", command=self.remove_task).grid(
            row=5, column=0, padx=8, pady=6, sticky="ew"
        )
        ttk.Button(main_frame, text="Clear Fields", command=self.clear_fields).grid(
            row=5, column=1, padx=8, pady=6, sticky="ew"
        )

        # Treeview for displaying tasks
        self.tasks_tree = ttk.Treeview(
            main_frame,
            columns=("Due Date", "Subject", "Description"),
            show="tree headings",
            height=12
        )
        self.tasks_tree.heading("#0", text="Task Name")
        self.tasks_tree.heading("Due Date", text="Due Date")
        self.tasks_tree.heading("Subject", text="Subject")
        self.tasks_tree.heading("Description", text="Description")

        self.tasks_tree.column("#0", width=180)
        self.tasks_tree.column("Due Date", width=120, anchor="center")
        self.tasks_tree.column("Subject", width=140, anchor="center")
        self.tasks_tree.column("Description", width=260)

        self.tasks_tree.grid(row=0, column=2, rowspan=6, padx=12, pady=6, sticky="nsew")

        # Bind a selection event so that tasks can be edited
        self.tasks_tree.bind("<<TreeviewSelect>>", self.load_task)

        # Allow the layout to expand naturally
        main_frame.columnconfigure(1, weight=1)
        main_frame.columnconfigure(2, weight=1)
        main_frame.rowconfigure(3, weight=1)

    def valid_date(self, date_text):
        # Check that the date follows the format DD/MM/YYYY
        try:
            datetime.strptime(date_text, "%d/%m/%Y")
            return True
        except ValueError:
            return False

    def add_task(self):
        # Read the values entered by the user
        task_name = self.task_name_var.get().strip()
        due_date = self.due_date_var.get().strip()
        subject = self.subject_var.get().strip()
        description = self.description_text.get("1.0", "end-1c").strip()

        # Check that the required fields are not empty
        if not task_name or not due_date or not subject:
            messagebox.showerror("Error", "Please complete the task name, due date, and subject.")
            return

        # Validate the date format
        if not self.valid_date(due_date):
            messagebox.showerror("Error", "Please enter the due date in the form DD/MM/YYYY.")
            return

        # Insert the task into the treeview
        self.tasks_tree.insert(
            "",
            "end",
            text=task_name,
            values=(due_date, subject, description)
        )

        # Clear the fields after insertion
        self.clear_fields()

    def load_task(self, event=None):
        # Load the selected task into the input fields
        selection = self.tasks_tree.selection()

        if not selection:
            return

        self.selected_item = selection[0]
        item_data = self.tasks_tree.item(self.selected_item)

        task_name = item_data["text"]
        due_date, subject, description = item_data["values"]

        self.task_name_var.set(task_name)
        self.due_date_var.set(due_date)
        self.subject_var.set(subject)

        self.description_text.delete("1.0", "end")
        self.description_text.insert("1.0", description)

    def update_task(self):
        # Update the currently selected task
        if not self.selected_item:
            messagebox.showwarning("Warning", "Please select a task to update.")
            return

        task_name = self.task_name_var.get().strip()
        due_date = self.due_date_var.get().strip()
        subject = self.subject_var.get().strip()
        description = self.description_text.get("1.0", "end-1c").strip()

        if not task_name or not due_date or not subject:
            messagebox.showerror("Error", "Please complete the task name, due date, and subject.")
            return

        if not self.valid_date(due_date):
            messagebox.showerror("Error", "Please enter the due date in the form DD/MM/YYYY.")
            return

        self.tasks_tree.item(
            self.selected_item,
            text=task_name,
            values=(due_date, subject, description)
        )

        self.clear_fields()

    def remove_task(self):
        # Remove the currently selected task
        selection = self.tasks_tree.selection()

        if not selection:
            messagebox.showwarning("Warning", "Please select a task to remove.")
            return

        self.tasks_tree.delete(selection[0])
        self.clear_fields()

    def clear_fields(self):
        # Clear all input fields and reset the selection
        self.task_name_var.set("")
        self.due_date_var.set("")
        self.subject_var.set("")
        self.description_text.delete("1.0", "end")
        self.selected_item = None

        # Remove the visual selection in the treeview
        for item in self.tasks_tree.selection():
            self.tasks_tree.selection_remove(item)

# Create the main application window
root = tk.Tk()

# Create and run the application
app = TaskManager(root)
root.mainloop()



###############################################################################
# Exercise 9
# Label: lst:tk_ex09
# Python solution to Exercise \ref{ex:tk_09}: a quiz application with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk
from tkinter import messagebox

class QuizApp:
    def __init__(self, root):
        # Store the main application window
        self.root = root
        self.root.title("High School Quiz")
        self.root.geometry("520x360")

        # Store the quiz questions in a list of dictionaries
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["London", "Berlin", "Paris", "Madrid"],
                "answer": "Paris"
            },
            {
                "question": "Which gas do plants absorb from the atmosphere?",
                "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Helium"],
                "answer": "Carbon Dioxide"
            },
            {
                "question": "What is 7 X 8?",
                "options": ["54", "56", "64", "58"],
                "answer": "56"
            }
        ]

        # Initialize the quiz state
        self.current_question = 0
        self.score = 0
        self.answer_checked = False

        # Create the title label
        self.title_label = tk.Label(
            root,
            text="Quiz Application",
            font=("Arial", 14, "bold")
        )
        self.title_label.pack(pady=10)

        # Create the label that displays the current question
        self.question_label = tk.Label(
            root,
            text="",
            wraplength=460,
            justify="left",
            font=("Arial", 11)
        )
        self.question_label.pack(pady=15)

        # Variable linked to the radio buttons
        self.option_var = tk.StringVar(value="")

        # Create a frame that will contain the answer options
        self.options_frame = tk.Frame(root)
        self.options_frame.pack(pady=10)

        # Create the feedback label
        self.feedback_label = tk.Label(root, text="", wraplength=460, justify="left")
        self.feedback_label.pack(pady=15)

        # Create a label that displays the current score
        self.score_label = tk.Label(root, text="Score: 0")
        self.score_label.pack(pady=5)

        # Create a frame for the control buttons
        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(pady=10)

        self.submit_button = tk.Button(
            self.buttons_frame,
            text="Submit",
            command=self.check_answer,
            width=12
        )
        self.submit_button.grid(row=0, column=0, padx=10)

        self.next_button = tk.Button(
            self.buttons_frame,
            text="Next",
            command=self.next_question,
            width=12
        )
        self.next_button.grid(row=0, column=1, padx=10)

        # Display the first question
        self.display_question()

    def display_question(self):
        # Reset the current answer state
        self.option_var.set("")
        self.answer_checked = False
        self.feedback_label.config(text="")

        # Recover the current question data
        question_data = self.questions[self.current_question]

        # Update the question text
        self.question_label.config(
            text=f"Question {self.current_question + 1}: {question_data['question']}"
        )

        # Remove the previous radio buttons
        for widget in self.options_frame.winfo_children():
            widget.destroy()

        # Create the new radio buttons for the current question
        for option in question_data["options"]:
            tk.Radiobutton(
                self.options_frame,
                text=option,
                variable=self.option_var,
                value=option,
                anchor="w",
                justify="left"
            ).pack(anchor="w", padx=10, pady=2)

    def check_answer(self):
        # Prevent repeated checking of the same question
        if self.answer_checked:
            return

        # Verify that the user selected an answer
        user_answer = self.option_var.get()
        if user_answer == "":
            messagebox.showwarning("Warning", "Please select an answer before submitting.")
            return

        # Compare the selected answer with the correct one
        correct_answer = self.questions[self.current_question]["answer"]

        if user_answer == correct_answer:
            self.feedback_label.config(text="Correct!", fg="green")
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
        else:
            self.feedback_label.config(
                text=f"Incorrect. The correct answer is: {correct_answer}.",
                fg="red"
            )

        self.answer_checked = True

    def next_question(self):
        # Ask the user to submit an answer before moving on
        if not self.answer_checked:
            messagebox.showwarning(
                "Warning",
                "Please submit your answer before moving to the next question."
            )
            return

        # Move to the next question if one remains
        self.current_question += 1

        if self.current_question < len(self.questions):
            self.display_question()
        else:
            self.question_label.config(text="Quiz completed.")
            self.feedback_label.config(
                text=f"Final score: {self.score} out of {len(self.questions)}.",
                fg="blue"
            )

            # Remove the old answer options
            for widget in self.options_frame.winfo_children():
                widget.destroy()

            # Disable the control buttons after completion
            self.submit_button.config(state="disabled")
            self.next_button.config(state="disabled")

# Create the main application window
root = tk.Tk()

# Create and run the quiz application
app = QuizApp(root)
root.mainloop()



###############################################################################
# Exercise 10
# Label: lst:tk_ex10
# Python solution to Exercise \ref{ex:tk_10}: a school event calendar with \texttt{\it \color{codeblue} tkinter}.
###############################################################################
import tkinter as tk
from tkinter import simpledialog, messagebox
from datetime import datetime

class EventCalendar:
    def __init__(self, root):
        # Store the main application window
        self.root = root
        self.root.title("School Event Calendar")
        self.root.geometry("500x380")

        # Dictionary used to store events by date
        self.events = {}

        # Create a frame for the date entry
        date_frame = tk.Frame(root)
        date_frame.pack(pady=15)

        tk.Label(date_frame, text="Date (DD/MM/YYYY):").pack(side="left", padx=5)

        self.date_var = tk.StringVar()
        self.date_entry = tk.Entry(date_frame, textvariable=self.date_var, width=15)
        self.date_entry.pack(side="left", padx=5)

        # Create the listbox used to display events
        self.event_listbox = tk.Listbox(root, width=50, height=12)
        self.event_listbox.pack(pady=15)

        # Create a frame for the action buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Add Event", command=self.add_event, width=12).grid(
            row=0, column=0, padx=6
        )
        tk.Button(button_frame, text="Delete Event", command=self.delete_event, width=12).grid(
            row=0, column=1, padx=6
        )
        tk.Button(button_frame, text="Show Events", command=self.show_events, width=12).grid(
            row=0, column=2, padx=6
        )

        # Create the status bar
        self.status = tk.StringVar()
        self.status.set("Welcome to the School Event Calendar.")
        self.status_bar = tk.Label(
            root,
            textvariable=self.status,
            bd=1,
            relief="sunken",
            anchor="w"
        )
        self.status_bar.pack(side="bottom", fill="x")

    def valid_date(self, date_text):
        # Check that the date follows the format DD/MM/YYYY and represents a real calendar date
        try:
            datetime.strptime(date_text, "%d/%m/%Y")
            return True
        except ValueError:
            return False

    def add_event(self):
        # Recover and validate the date
        date = self.date_var.get().strip()

        if not self.valid_date(date):
            messagebox.showerror("Error", "Please enter a valid date in the form DD/MM/YYYY.")
            self.status.set("Invalid date format.")
            return

        # Ask the user for the event description
        event = simpledialog.askstring("Add Event", "Enter the event:")

        if event is None:
            self.status.set("Event creation cancelled.")
            return

        event = event.strip()
        if event == "":
            messagebox.showwarning("Warning", "The event description cannot be empty.")
            self.status.set("Empty event not added.")
            return

        # Add the event to the dictionary
        if date not in self.events:
            self.events[date] = []

        self.events[date].append(event)
        self.status.set(f"Event added for {date}.")
        self.show_events()

    def delete_event(self):
        # Recover and validate the date
        date = self.date_var.get().strip()

        if not self.valid_date(date):
            messagebox.showerror("Error", "Please enter a valid date in the form DD/MM/YYYY.")
            self.status.set("Invalid date format.")
            return

        if date not in self.events or not self.events[date]:
            self.status.set(f"No events found for {date}.")
            return

        # Check that an event is selected
        selection = self.event_listbox.curselection()
        if not selection:
            self.status.set("Please select an event to delete.")
            return

        index = selection[0]
        del self.events[date][index]

        # Remove the date key if no events remain
        if not self.events[date]:
            del self.events[date]

        self.status.set(f"Event deleted for {date}.")
        self.show_events()

    def show_events(self):
        # Recover and validate the date
        date = self.date_var.get().strip()

        if not self.valid_date(date):
            messagebox.showerror("Error", "Please enter a valid date in the form DD/MM/YYYY.")
            self.status.set("Invalid date format.")
            return

        # Clear the current list display
        self.event_listbox.delete(0, tk.END)

        # Display the events for the selected date
        if date in self.events and self.events[date]:
            for event in self.events[date]:
                self.event_listbox.insert(tk.END, event)
            self.status.set(f"Showing events for {date}.")
        else:
            self.status.set(f"No events found for {date}.")

# Create the main application window
root = tk.Tk()

# Create and run the school event calendar
app = EventCalendar(root)
root.mainloop()


