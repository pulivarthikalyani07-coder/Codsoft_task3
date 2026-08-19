import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Password length must be greater than 0")
            return

        characters = ""

        if letters_var.get():
            characters += string.ascii_letters

        if numbers_var.get():
            characters += string.digits

        if symbols_var.get():
            characters += string.punctuation

        if not characters:
            messagebox.showerror("Error", "Select at least one character type")
            return

        password = ''.join(random.choice(characters) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "Generate a password first")

# Main Window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("450x350")
root.resizable(False, False)

title_label = tk.Label(
    root,
    text="Random Password Generator",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=10)

# Password Length
tk.Label(root, text="Password Length:", font=("Arial", 11)).pack()

length_entry = tk.Entry(root, width=10, font=("Arial", 12))
length_entry.pack(pady=5)
length_entry.insert(0, "12")

# Checkboxes
letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(
    root,
    text="Include Letters",
    variable=letters_var
).pack()

tk.Checkbutton(
    root,
    text="Include Numbers",
    variable=numbers_var
).pack()

tk.Checkbutton(
    root,
    text="Include Symbols",
    variable=symbols_var
).pack()

# Generate Button
generate_btn = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    font=("Arial", 11, "bold"),
    width=20
)
generate_btn.pack(pady=15)

# Password Output
password_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12),
    justify="center"
)
password_entry.pack(pady=10)

# Copy Button
copy_btn = tk.Button(
    root,
    text="Copy Password",
    command=copy_password,
    font=("Arial", 11),
    width=15
)
copy_btn.pack(pady=10)

root.mainloop()