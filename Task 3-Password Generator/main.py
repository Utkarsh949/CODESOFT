import tkinter as tk
import random, string

def generate():
    chars = ""
    if upper.get(): chars += string.ascii_uppercase
    if lower.get(): chars += string.ascii_lowercase
    if digit.get(): chars += string.digits
    if symbol.get(): chars += string.punctuation

    if chars:
        password.set("".join(random.choice(chars) for _ in range(length.get())))
    else:
        password.set("Select an option")

def copy():
    root.clipboard_clear()
    root.clipboard_append(password.get())

root = tk.Tk()
root.title("Password Generator")
root.geometry("300x250")

length = tk.IntVar(value=8)
password = tk.StringVar()

tk.Label(root, text="Password Length").pack()
tk.Spinbox(root, from_=4, to=30, textvariable=length).pack()

upper = tk.BooleanVar(value=True)
lower = tk.BooleanVar(value=True)
digit = tk.BooleanVar(value=True)
symbol = tk.BooleanVar()

tk.Checkbutton(root, text="Uppercase", variable=upper).pack()
tk.Checkbutton(root, text="Lowercase", variable=lower).pack()
tk.Checkbutton(root, text="Digits", variable=digit).pack()
tk.Checkbutton(root, text="Symbols", variable=symbol).pack()

tk.Button(root, text="Generate", command=generate).pack(pady=5)

tk.Entry(root, textvariable=password, width=25).pack(pady=5)

tk.Button(root, text="Copy", command=copy).pack()

root.mainloop()