import tkinter as tk
from tkinter import messagebox
import re
import random
import string

# Function to analyze password strength
def check_password():
    password = entry.get()

    strength = 0
    remarks = []

    # Length check
    if len(password) >= 8:
        strength += 1
    else:
        remarks.append("Use at least 8 characters")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        remarks.append("Add uppercase letters")

    # Lowercase check
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks.append("Add lowercase letters")

    # Number check
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        remarks.append("Add numbers")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        remarks.append("Add special characters")

    # Result
    if strength <= 2:
        result = "Weak Password"
        color = "red"
    elif strength <= 4:
        result = "Medium Password"
        color = "orange"
    else:
        result = "Strong Password"
        color = "green"

    result_label.config(text=result, fg=color)

    if remarks:
        suggestion_label.config(text="\n".join(remarks))
    else:
        suggestion_label.config(text="Excellent Password!")

# Function to generate strong password
def generate_password():
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    strong_password = ''.join(random.choice(characters) for i in range(12))
    entry.delete(0, tk.END)
    entry.insert(0, strong_password)

# GUI Window
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("500x400")
root.config(bg="#f0f0f0")

# Title
title = tk.Label(root, text="Password Strength Analyzer",
                 font=("Arial", 18, "bold"),
                 bg="#f0f0f0")
title.pack(pady=20)

# Entry
entry = tk.Entry(root, width=35, font=("Arial", 14), show="*")
entry.pack(pady=10)

# Check Button
check_btn = tk.Button(root,
                      text="Check Strength",
                      font=("Arial", 12),
                      bg="blue",
                      fg="white",
                      command=check_password)
check_btn.pack(pady=10)

# Generate Password Button
generate_btn = tk.Button(root,
                         text="Generate Strong Password",
                         font=("Arial", 12),
                         bg="green",
                         fg="white",
                         command=generate_password)
generate_btn.pack(pady=10)

# Result Labels
result_label = tk.Label(root,
                        text="",
                        font=("Arial", 16, "bold"),
                        bg="#f0f0f0")
result_label.pack(pady=10)

suggestion_label = tk.Label(root,
                            text="",
                            font=("Arial", 11),
                            bg="#f0f0f0",
                            fg="black")
suggestion_label.pack()

# Run app
root.mainloop()
