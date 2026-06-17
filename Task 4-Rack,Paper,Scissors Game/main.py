import tkinter as tk
import random

player = 0
computer = 0

def play(user):
    global player, computer

    choices = ["Rock", "Paper", "Scissors"]
    comp = random.choice(choices)

    computer_choice.config(text="Computer: " + comp)

    if user == comp:
        result.config(text="Tie!")

    elif (user == "Rock" and comp == "Scissors") or \
         (user == "Paper" and comp == "Rock") or \
         (user == "Scissors" and comp == "Paper"):
        player += 1
        result.config(text="You Win!")

    else:
        computer += 1
        result.config(text="Computer Wins!")

    score.config(text=f"You: {player}   Computer: {computer}")

def reset():
    global player, computer
    player = 0
    computer = 0
    score.config(text="You: 0   Computer: 0")
    result.config(text="")
    computer_choice.config(text="Computer: ")

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("300x250")

tk.Label(root, text="Rock Paper Scissors",
         font=("Arial", 14)).pack(pady=10)

score = tk.Label(root, text="You: 0   Computer: 0")
score.pack()

computer_choice = tk.Label(root, text="Computer: ")
computer_choice.pack(pady=10)

result = tk.Label(root, text="")
result.pack()

tk.Button(root, text="Rock",
          command=lambda: play("Rock")).pack(pady=2)

tk.Button(root, text="Paper",
          command=lambda: play("Paper")).pack(pady=2)

tk.Button(root, text="Scissors",
          command=lambda: play("Scissors")).pack(pady=2)

tk.Button(root, text="Reset",
          command=reset).pack(pady=10)

root.mainloop()