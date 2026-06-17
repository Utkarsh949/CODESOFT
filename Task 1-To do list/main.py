import tkinter as tk
from tkinter import messagebox

FILE = "tasks.txt"

def add_task():
    task = entry.get().strip()
    if task == "":
        messagebox.showwarning("Warning", "Enter a task")
        return
    task_list.insert(tk.END, task)
    entry.delete(0, tk.END)
    save_tasks()

def delete_task():
    try:
        task_list.delete(task_list.curselection())
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task")

def clear_tasks():
    if messagebox.askyesno("Clear", "Delete all tasks?"):
        task_list.delete(0, tk.END)
        save_tasks()

def save_tasks():
    with open(FILE, "w") as f:
        for i in range(task_list.size()):
            f.write(task_list.get(i) + "\n")

def load_tasks():
    try:
        with open(FILE, "r") as f:
            for task in f:
                task_list.insert(tk.END, task.strip())
    except FileNotFoundError:
        pass

root = tk.Tk()
root.title("To-Do List")
root.geometry("300x400")
root.resizable(False, False)

title = tk.Label(root, text="To-Do List", font=("Arial", 16, "bold"))
title.pack(pady=10)

entry = tk.Entry(root, width=30)
entry.pack(pady=5)

add_btn = tk.Button(root, text="Add Task", width=15, command=add_task)
add_btn.pack(pady=5)

task_list = tk.Listbox(root, width=35, height=12)
task_list.pack(pady=10)

delete_btn = tk.Button(root, text="Delete Task", width=15, command=delete_task)
delete_btn.pack(pady=5)

clear_btn = tk.Button(root, text="Clear All", width=15, command=clear_tasks)
clear_btn.pack(pady=5)

load_tasks()
root.mainloop()