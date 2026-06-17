import tkinter as tk
from tkinter import messagebox

contacts = {}

def add_contact():
    name = name_entry.get()

    try:
        phone = int(phone_entry.get())
    except ValueError:
        messagebox.showwarning("Error", "Phone number must be an integer")
        return

    if name == "":
        messagebox.showwarning("Error", "Enter name")
        return

    contacts[name] = phone
    refresh()

    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

def refresh():
    listbox.delete(0, tk.END)

    for name, phone in contacts.items():
        listbox.insert(tk.END, f"{name} - {phone}")

def view_contact():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Error", "Select a contact")
        return

    data = listbox.get(selected[0])
    name = data.split(" - ")[0]

    messagebox.showinfo(
        "Contact",
        f"Name: {name}\nPhone: {contacts[name]}"
    )

def update_contact():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Error", "Select a contact")
        return

    old = listbox.get(selected[0])
    old_name = old.split(" - ")[0]

    new_name = name_entry.get()

    try:
        new_phone = int(phone_entry.get())
    except ValueError:
        messagebox.showwarning("Error", "Phone number must be an integer")
        return

    if new_name == "":
        messagebox.showwarning("Error", "Enter new details")
        return

    del contacts[old_name]
    contacts[new_name] = new_phone

    refresh()

    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

def delete_contact():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Error", "Select a contact")
        return

    data = listbox.get(selected[0])
    name = data.split(" - ")[0]

    del contacts[name]
    refresh()

root = tk.Tk()
root.title("Contact Book")
root.geometry("400x400")

title = tk.Label(
    root,
    text="Contact Book",
    font=("Arial", 16)
)
title.pack(pady=10)

tk.Label(root, text="Name").pack()

name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=5)

tk.Label(root, text="Phone").pack()

phone_entry = tk.Entry(root, width=30)
phone_entry.pack(pady=5)

tk.Button(
    root,
    text="Add Contact",
    command=add_contact
).pack(pady=5)

tk.Button(
    root,
    text="View Contact",
    command=view_contact
).pack(pady=5)

tk.Button(
    root,
    text="Update Contact",
    command=update_contact
).pack(pady=5)

tk.Button(
    root,
    text="Delete Contact",
    command=delete_contact
).pack(pady=5)

listbox = tk.Listbox(
    root,
    width=40,
    height=10
)
listbox.pack(pady=10)

root.mainloop()