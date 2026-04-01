"""A Sudoku solver with \texttt{\it \color{codeblue} tkinter} and recursive backtracking"""

import tkinter as tk
from tkinter import messagebox

class SudokuGUI:
    """
    A graphical Sudoku solver.
    The user enters the known values of a puzzle,
    and the program attempts to complete the grid.
    """

    def __init__(self, master):
        self.master = master
        self.master.title("Sudoku Solver")

        # Store the Sudoku grid and the associated entry widgets.
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.entries = [[None for _ in range(9)] for _ in range(9)]

        self.create_grid()
        self.create_buttons()

    def create_grid(self):
        """
        Create the 9x9 grid of entry widgets.
        Different background colors distinguish the 3x3 sub-grids.
        """
        colors = [
            "#f8d7da", "#d4edda", "#d6e4ff",
            "#fff3cd", "#d1ecf1", "#f3d9fa",
            "#e2e3e5", "#ffe5b4", "#d6f5ff"
        ]

        for row in range(9):
            for col in range(9):
                color_index = (row // 3) * 3 + (col // 3)

                entry = tk.Entry(
                    self.master,
                    width=3,
                    font=("Helvetica", 18),
                    justify="center",
                    bg=colors[color_index]
                )
                entry.grid(row=row, column=col, padx=1, pady=1, ipady=5)
                self.entries[row][col] = entry

    def create_buttons(self):
        """
        Create the buttons used to solve or clear the puzzle.
        """
        solve_button = tk.Button(
            self.master,
            text="Solve",
            command=self.solve,
            width=12
        )
        solve_button.grid(row=9, column=0, columnspan=4, pady=10, sticky="ew")

        clear_button = tk.Button(
            self.master,
            text="Clear",
            command=self.clear_board,
            width=12
        )
        clear_button.grid(row=9, column=5, columnspan=4, pady=10, sticky="ew")

    def read_board(self):
        """
        Read the values entered by the user.
        Empty cells are interpreted as zeros.
        """
        for row in range(9):
            for col in range(9):
                value = self.entries[row][col].get().strip()

                if value == "":
                    self.board[row][col] = 0
                elif value.isdigit() and 1 <= int(value) <= 9:
                    self.board[row][col] = int(value)
                else:
                    raise ValueError(
                        "Each cell must contain either nothing or an integer from 1 to 9."
                    )

        if not self.is_board_consistent():
            raise ValueError(
                "The initial grid is inconsistent. Please check the rows, columns, and sub-grids."
            )

    def cell_is_consistent(self, row, col):
        """
        Check whether the current nonzero value in one cell
        is compatible with the rest of the grid.
        """
        value = self.board[row][col]

        if value == 0:
            return True

        for current_col in range(9):
            if current_col != col and self.board[row][current_col] == value:
                return False

        for current_row in range(9):
            if current_row != row and self.board[current_row][col] == value:
                return False

        start_row = 3 * (row // 3)
        start_col = 3 * (col // 3)

        for current_row in range(start_row, start_row + 3):
            for current_col in range(start_col, start_col + 3):
                if (current_row != row or current_col != col) and self.board[current_row][current_col] == value:
                    return False

        return True

    def is_board_consistent(self):
        """
        Verify that all pre-filled cells satisfy Sudoku constraints.
        """
        for row in range(9):
            for col in range(9):
                if not self.cell_is_consistent(row, col):
                    return False
        return True

    def update_board(self):
        """
        Display the current contents of the board in the interface.
        """
        for row in range(9):
            for col in range(9):
                self.entries[row][col].delete(0, tk.END)
                if self.board[row][col] != 0:
                    self.entries[row][col].insert(0, str(self.board[row][col]))

    def clear_board(self):
        """
        Reset the internal grid and clear all entry widgets.
        """
        self.board = [[0 for _ in range(9)] for _ in range(9)]

        for row in range(9):
            for col in range(9):
                self.entries[row][col].delete(0, tk.END)

    def find_empty_cell(self):
        """
        Return the position of the first empty cell.
        If the grid is complete, return None.
        """
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    return row, col
        return None

    def is_valid_placement(self, number, row, col):
        """
        Check whether a number can be placed in a given cell
        without violating Sudoku rules.
        """
        for current_col in range(9):
            if self.board[row][current_col] == number:
                return False

        for current_row in range(9):
            if self.board[current_row][col] == number:
                return False

        start_row = 3 * (row // 3)
        start_col = 3 * (col // 3)

        for current_row in range(start_row, start_row + 3):
            for current_col in range(start_col, start_col + 3):
                if self.board[current_row][current_col] == number:
                    return False

        return True

    def solve_sudoku(self):
        """
        Solve the puzzle by recursive backtracking.
        """
        empty_cell = self.find_empty_cell()

        if empty_cell is None:
            return True

        row, col = empty_cell

        for number in range(1, 10):
            if self.is_valid_placement(number, row, col):
                self.board[row][col] = number

                if self.solve_sudoku():
                    return True

                # Undo the tentative choice and continue the search.
                self.board[row][col] = 0

        return False

    def solve(self):
        """
        Read the puzzle, attempt to solve it,
        and update the graphical interface.
        """
        try:
            self.read_board()

            if self.solve_sudoku():
                self.update_board()
                messagebox.showinfo("Sudoku Solver", "The puzzle has been solved.")
            else:
                messagebox.showinfo("Sudoku Solver", "No solution exists for this puzzle.")

        except ValueError as error:
            messagebox.showerror("Invalid input", str(error))

def main():
    root = tk.Tk()
    SudokuGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
