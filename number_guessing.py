import tkinter as tk
from tkinter import messagebox
import random

def new_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    feedback_label.config(text="I'm thinking of a number between 1 and 100!", fg="white")
    attempts_label.config(text="Attempts: 0")
    entry.delete(0, tk.END)
    entry.focus()

def check_guess():
    global attempts
    try:
        guess = int(entry.get())
        if guess < 1 or guess > 100:
            messagebox.showwarning("Invalid", "Please enter a number between 1 and 100!")
            return
        attempts += 1
        attempts_label.config(text=f"Attempts: {attempts}")

        if guess < secret_number:
            feedback_label.config(text="📈 Too Low! Try Higher!", fg="orange")
        elif guess > secret_number:
            feedback_label.config(text="📉 Too High! Try Lower!", fg="orange")
        else:
            feedback_label.config(text=f"🎉 Correct! You got it in {attempts} attempts!", fg="lightgreen")
            messagebox.showinfo("You Won!", f"Amazing! The number was {secret_number}!\nYou guessed it in {attempts} attempts!")
            new_game()

        entry.delete(0, tk.END)
        entry.focus()
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

# Window setup
window = tk.Tk()
window.title("Number Guessing Game")
window.geometry("450x350")
window.configure(bg="#2b2b3b")
window.resizable(False, False)

# Title
tk.Label(window, text="🔢 Number Guessing Game", font=("Arial", 16, "bold"),
         bg="#2b2b3b", fg="white").pack(pady=15)

# Feedback
feedback_label = tk.Label(window, text="I'm thinking of a number between 1 and 100!",
                           font=("Arial", 11), bg="#2b2b3b", fg="white", wraplength=380)
feedback_label.pack(pady=10)

# Input
tk.Label(window, text="Enter your guess:", font=("Arial", 12),
         bg="#2b2b3b", fg="white").pack()
entry = tk.Entry(window, font=("Arial", 14), width=10, justify="center")
entry.pack(pady=8)
window.bind('<Return>', lambda e: check_guess())

# Buttons
btn_frame = tk.Frame(window, bg="#2b2b3b")
btn_frame.pack(pady=5)
tk.Button(btn_frame, text="Guess!", font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white", width=10, command=check_guess).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="New Game", font=("Arial", 12, "bold"),
          bg="#2196F3", fg="white", width=10, command=new_game).grid(row=0, column=1, padx=5)

# Attempts
attempts_label = tk.Label(window, text="Attempts: 0", font=("Arial", 12),
                           bg="#2b2b3b", fg="white")
attempts_label.pack(pady=10)

# Start
secret_number = 0
attempts = 0
new_game()
window.mainloop()