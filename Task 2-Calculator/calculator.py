import tkinter as tk

def press(value):
    current = entry.get()
    if value == "=":
        try:
            result = str(eval(current))
            entry.set(result)
        except Exception:
            entry.set("Error")
    elif value == "C":
        entry.set("")
    elif value == "Back":
        entry.set(current[:-1])
    else:
        entry.set(current + value)

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

entry = tk.StringVar()
display = tk.Entry(root, textvariable=entry, font=("Arial", 18), justify="right")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

buttons = ["7","8","9","/","4","5","6","*","1","2","3","-","C","0","=","+","Back","(",")","."]

row = 1
col = 0

for button in buttons:
    tk.Button(root, text=button, width=6, height=2, font=("Arial", 12), command=lambda b=button: press(b)).grid(row=row, column=col, padx=3, pady=3)
    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()