"""A countdown timer built with \texttt{\it \color{codeblue} tkinter}"""

import tkinter as tk
from tkinter import messagebox

class CountdownTimer:
    """
    A graphical countdown timer.
    The user enters a duration, starts the countdown,
    and may pause or reset it at any time.
    """

    def __init__(self, master):
        self.master = master
        self.master.title("Countdown Timer")
        self.master.geometry("420x320")

        # Store the remaining time in seconds and the current state of the timer.
        self.remaining_time = 0
        self.running = False

        # Create the title and the input fields.
        tk.Label(
            master,
            text="Enter the countdown duration",
            font=("Helvetica", 16)
        ).pack(pady=10)

        tk.Label(master, text="Hours:", font=("Helvetica", 12)).pack()
        self.hours_entry = tk.Entry(master, font=("Helvetica", 12), width=10, justify="center")
        self.hours_entry.pack()

        tk.Label(master, text="Minutes:", font=("Helvetica", 12)).pack()
        self.minutes_entry = tk.Entry(master, font=("Helvetica", 12), width=10, justify="center")
        self.minutes_entry.pack()

        tk.Label(master, text="Seconds:", font=("Helvetica", 12)).pack()
        self.seconds_entry = tk.Entry(master, font=("Helvetica", 12), width=10, justify="center")
        self.seconds_entry.pack()

        # Create the control buttons.
        self.start_button = tk.Button(
            master,
            text="Start",
            command=self.start_timer,
            font=("Helvetica", 12)
        )
        self.start_button.pack(pady=5)

        self.stop_button = tk.Button(
            master,
            text="Pause",
            command=self.stop_timer,
            state=tk.DISABLED,
            font=("Helvetica", 12)
        )
        self.stop_button.pack(pady=5)

        self.reset_button = tk.Button(
            master,
            text="Reset",
            command=self.reset_timer,
            font=("Helvetica", 12)
        )
        self.reset_button.pack(pady=5)

        # Create the label that displays the remaining time.
        self.time_label = tk.Label(master, text="00:00:00", font=("Helvetica", 18))
        self.time_label.pack(pady=15)

    def start_timer(self):
        """
        Start the countdown, or resume it if it was paused.
        """
        if self.running:
            return

        if self.remaining_time > 0:
            self.running = True
            self.stop_button.config(state=tk.NORMAL)
            self.update_timer()
            return

        try:
            hours = int(self.hours_entry.get()) if self.hours_entry.get() else 0
            minutes = int(self.minutes_entry.get()) if self.minutes_entry.get() else 0
            seconds = int(self.seconds_entry.get()) if self.seconds_entry.get() else 0

            if hours < 0 or minutes < 0 or seconds < 0:
                raise ValueError

            if minutes >= 60 or seconds >= 60:
                messagebox.showerror(
                    "Invalid time",
                    "Minutes and seconds must each be between 0 and 59."
                )
                return

            self.remaining_time = hours * 3600 + minutes * 60 + seconds

            if self.remaining_time == 0:
                messagebox.showerror(
                    "Invalid time",
                    "Please enter a duration greater than zero."
                )
                return

            self.running = True
            self.stop_button.config(state=tk.NORMAL)
            self.update_timer()

        except ValueError:
            messagebox.showerror(
                "Invalid input",
                "Please enter non-negative integers only."
            )

    def update_timer(self):
        """
        Update the displayed time every second until the countdown ends.
        """
        if not self.running:
            return

        hours, remainder = divmod(self.remaining_time, 3600)
        minutes, seconds = divmod(remainder, 60)
        self.time_label.config(text=f"{hours:02}:{minutes:02}:{seconds:02}")

        if self.remaining_time > 0:
            self.remaining_time -= 1
            self.master.after(1000, self.update_timer)
        else:
            self.running = False
            self.stop_button.config(state=tk.DISABLED)
            messagebox.showinfo("Countdown finished", "Time is up!")

    def stop_timer(self):
        """
        Pause the countdown without clearing the current value.
        """
        self.running = False
        self.stop_button.config(state=tk.DISABLED)

    def reset_timer(self):
        """
        Reset the timer, clear the input fields, and restore the default display.
        """
        self.running = False
        self.remaining_time = 0

        self.hours_entry.delete(0, tk.END)
        self.minutes_entry.delete(0, tk.END)
        self.seconds_entry.delete(0, tk.END)

        self.time_label.config(text="00:00:00")
        self.stop_button.config(state=tk.DISABLED)

def main():
    root = tk.Tk()
    CountdownTimer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
