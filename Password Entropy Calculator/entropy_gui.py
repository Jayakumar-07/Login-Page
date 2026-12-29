import tkinter as tk
from tkinter import ttk, messagebox
import math

# Calculate entropy
def calculate_entropy():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror(
                "Error", "Length must be greater than zero."
            )
            return

        pool = 0
        selected = []

        if upper_var.get():
            pool += 26
            selected.append("Uppercase")

        if lower_var.get():
            pool += 26
            selected.append("Lowercase")

        if digit_var.get():
            pool += 10
            selected.append("Digits")

        if special_var.get():
            pool += 32
            selected.append("Special characters")

        if pool == 0:
            messagebox.showerror(
                "Error", "Select at least one character type."
            )
            return

        entropy = length * math.log2(pool)
        log_combinations = length * math.log10(pool)

        exponent = math.floor(log_combinations)
        mantissa = 10 ** (log_combinations - exponent)

        entropy_label.config(
            text=f"{entropy:.2f} bits"
        )

        pool_label.config(
            text=f"Character pool: {pool}"
        )

        combinations_label.config(
            text=f"{mantissa:.2f} x 10^{exponent}"
        )

        selected_label.config(
            text="Selected: " + ", ".join(selected)
        )

        # Visual scale only, not a security rating
        progress["value"] = min(entropy / 128 * 100, 100)

    except ValueError:
        messagebox.showerror(
            "Error", "Please enter a valid number."
        )


# Clear all fields
def clear_fields():
    length_entry.delete(0, tk.END)

    upper_var.set(False)
    lower_var.set(False)
    digit_var.set(False)
    special_var.set(False)

    entropy_label.config(text="-- bits")
    pool_label.config(text="Character pool: --")
    combinations_label.config(text="--")
    selected_label.config(text="Selected: --")
    progress["value"] = 0


# Main window
root = tk.Tk()
root.title("Password Entropy Calculator")
root.geometry("480x570")
root.configure(bg="#101827")
root.resizable(False, False)

# Variables
upper_var = tk.BooleanVar()
lower_var = tk.BooleanVar()
digit_var = tk.BooleanVar()
special_var = tk.BooleanVar()

# Heading
tk.Label(
    root,
    text="PASSWORD ENTROPY CALCULATOR",
    font=("Arial", 16, "bold"),
    bg="#101827",
    fg="white"
).pack(pady=20)

# Input section
tk.Label(
    root,
    text="Password Length",
    bg="#101827",
    fg="white",
    font=("Arial", 11)
).pack()

length_entry = tk.Entry(
    root,
    font=("Arial", 12),
    justify="center"
)
length_entry.pack(pady=8)

# Character selection
tk.Label(
    root,
    text="Select Character Types",
    bg="#101827",
    fg="white",
    font=("Arial", 11, "bold")
).pack(pady=10)

options = [
    ("Uppercase (A-Z)", upper_var),
    ("Lowercase (a-z)", lower_var),
    ("Numbers (0-9)", digit_var),
    ("Special Characters", special_var)
]

for name, variable in options:
    tk.Checkbutton(
        root,
        text=name,
        variable=variable,
        bg="#101827",
        fg="white",
        selectcolor="#263449",
        activebackground="#101827",
        activeforeground="white",
        font=("Arial", 10)
    ).pack(anchor="w", padx=125)

# Calculate button
tk.Button(
    root,
    text="Calculate Entropy",
    command=calculate_entropy,
    bg="#2563EB",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=7
).pack(pady=18)

# Results
entropy_label = tk.Label(
    root,
    text="-- bits",
    bg="#101827",
    fg="#38BDF8",
    font=("Arial", 20, "bold")
)
entropy_label.pack(pady=5)

pool_label = tk.Label(
    root,
    text="Character pool: --",
    bg="#101827",
    fg="white"
)
pool_label.pack(pady=4)

combinations_label = tk.Label(
    root,
    text="--",
    bg="#101827",
    fg="white"
)
combinations_label.pack(pady=4)

selected_label = tk.Label(
    root,
    text="Selected: --",
    bg="#101827",
    fg="#CBD5E1",
    wraplength=420
)
selected_label.pack(pady=5)

# Progress bar
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Custom.Horizontal.TProgressbar",
    troughcolor="#263449",
    background="#38BDF8"
)

progress = ttk.Progressbar(
    root,
    style="Custom.Horizontal.TProgressbar",
    length=300,
    maximum=100
)
progress.pack(pady=12)

tk.Label(
    root,
    text="Visual scale: 0–128 bits (not a security rating)",
    bg="#101827",
    fg="#94A3B8",
    font=("Arial", 8)
).pack()

# Clear button
tk.Button(
    root,
    text="Clear",
    command=clear_fields,
    bg="#475569",
    fg="white",
    padx=20
).pack(pady=12)

root.mainloop()