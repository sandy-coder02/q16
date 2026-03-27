import tkinter as tk
import random

choices = ["Rock", "Paper", "Scissors"]

def play(user_choice):
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "Draw 🤝"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win 🎉"
    else:
        result = "You Lose 😢"

    result_label.config(
        text=f"You: {user_choice} | Computer: {computer_choice}\n{result}"
    )

# Create window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x250")

# Title
tk.Label(root, text="Rock Paper Scissors", font=("Arial", 16)).pack(pady=10)

# Buttons
tk.Button(root, text="Rock", width=10, command=lambda: play("Rock")).pack(pady=5)
tk.Button(root, text="Paper", width=10, command=lambda: play("Paper")).pack(pady=5)
tk.Button(root, text="Scissors", width=10, command=lambda: play("Scissors")).pack(pady=5)

# Result
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=15)

# Run app
root.mainloop()