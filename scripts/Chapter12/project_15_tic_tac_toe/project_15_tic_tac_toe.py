"""Tic-Tac-Toe game with \texttt{\it \color{codeblue} tkinter} and minimax"""

import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    """
    A graphical Tic-Tac-Toe game in which a human player
    competes against a computer-controlled opponent.
    The computer chooses its moves with the minimax algorithm.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")

        # The board is represented by a list of 9 cells.
        # Each cell contains either " ", "X", or "O".
        self.board = [" " for _ in range(9)]

        # The human player uses X, and the computer uses O.
        self.human_player = "X"
        self.ai_player = "O"

        # Create the graphical buttons of the 3x3 grid.
        self.buttons = []
        for row in range(3):
            for col in range(3):
                button = tk.Button(
                    self.root,
                    text="",
                    font=("Arial", 24),
                    width=5,
                    height=2,
                    command=lambda index=3 * row + col: self.human_move(index)
                )
                button.grid(row=row, column=col, padx=3, pady=3)
                self.buttons.append(button)

        # Add a button to restart the game.
        restart_button = tk.Button(
            self.root,
            text="Restart",
            font=("Arial", 12),
            command=self.reset_game
        )
        restart_button.grid(row=3, column=0, columnspan=3, sticky="ew", pady=5)

    def human_move(self, index):
        """
        Process the move chosen by the human player.
        """
        if self.board[index] != " ":
            return

        self.board[index] = self.human_player
        self.update_buttons()

        if self.check_winner(self.human_player):
            self.end_game("You win!")
            return

        if self.is_draw():
            self.end_game("It is a draw.")
            return

        self.ai_move()

    def ai_move(self):
        """
        Let the computer choose the best possible move
        with the minimax algorithm.
        """
        best_score = -float("inf")
        best_move = None

        for move in self.available_moves():
            self.board[move] = self.ai_player
            score = self.minimax(False)
            self.board[move] = " "

            if score > best_score:
                best_score = score
                best_move = move

        if best_move is not None:
            self.board[best_move] = self.ai_player
            self.update_buttons()

            if self.check_winner(self.ai_player):
                self.end_game("The computer wins.")
                return

            if self.is_draw():
                self.end_game("It is a draw.")

    def minimax(self, is_maximizing):
        """
        Evaluate the board recursively.

        If is_maximizing is True, it is the computer's turn.
        If is_maximizing is False, it is the human player's turn.
        """
        if self.check_winner(self.ai_player):
            return 1
        if self.check_winner(self.human_player):
            return -1
        if self.is_draw():
            return 0

        if is_maximizing:
            best_score = -float("inf")
            for move in self.available_moves():
                self.board[move] = self.ai_player
                score = self.minimax(False)
                self.board[move] = " "
                best_score = max(best_score, score)
            return best_score
        else:
            best_score = float("inf")
            for move in self.available_moves():
                self.board[move] = self.human_player
                score = self.minimax(True)
                self.board[move] = " "
                best_score = min(best_score, score)
            return best_score

    def available_moves(self):
        """
        Return the indices of all empty cells.
        """
        return [index for index, value in enumerate(self.board) if value == " "]

    def check_winner(self, player):
        """
        Check whether the given player has a winning combination.
        """
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]              # Diagonals
        ]

        for combination in winning_combinations:
            if all(self.board[index] == player for index in combination):
                return True

        return False

    def is_draw(self):
        """
        Determine whether the board is full and no player has won.
        """
        return " " not in self.board

    def update_buttons(self):
        """
        Update the graphical grid so that it matches the current board.
        """
        for index in range(9):
            self.buttons[index].config(text=self.board[index])

    def end_game(self, message):
        """
        Display the result and disable the game board.
        """
        messagebox.showinfo("Game Over", message)
        for button in self.buttons:
            button.config(state=tk.DISABLED)

    def reset_game(self):
        """
        Reset the board and reactivate all buttons.
        """
        self.board = [" " for _ in range(9)]
        for button in self.buttons:
            button.config(text="", state=tk.NORMAL)

def main():
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()

if __name__ == "__main__":
    main()
