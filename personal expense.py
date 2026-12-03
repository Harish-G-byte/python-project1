 
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

FILE = "transactions.json"

# ---------------- DATA STORAGE ----------------

def load_data():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

transactions = load_data()


def save_data():
    with open(FILE, "w") as file:
        json.dump(transactions, file, indent=4)


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Personal Expense Tracker")
root.geometry("900x650")
root.minsize(750, 550)
root.configure(bg="#151525")

BG = "#151525"
CARD = "#24243B"
WHITE = "#FFFFFF"
PURPLE = "#8067F5"
GREEN = "#2ECC71"
RED = "#FF5C5C"

# ---------------- TITLE ----------------

tk.Label(
    root,
    text="PERSONAL EXPENSE TRACKER",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=PURPLE
).pack(pady=15)

tk.Label(
    root,
    text="Manage your money. Track your spending.",
    font=("Arial", 11),
    bg=BG,
    fg=WHITE
).pack()

# ---------------- SUMMARY CARDS ----------------

summary = tk.Frame(root, bg=BG)
summary.pack(fill="x", padx=20, pady=20)

def create_card(title, color):
    frame = tk.Frame(summary, bg=CARD, padx=20, pady=15)
    frame.pack(side="left", expand=True, fill="x", padx=7)

    tk.Label(
        frame,
        text=title,
        bg=CARD,
        fg=WHITE,
        font=("Arial", 11, "bold")
    ).pack()

    value = tk.Label(
        frame,
        text="₹0.00",
        bg=CARD,
        fg=color,
        font=("Arial", 19, "bold")
    )
    value.pack(pady=8)

    return value

income_label = create_card("TOTAL INCOME", GREEN)
expense_label = create_card("TOTAL EXPENSE", RED)
balance_label = create_card("BALANCE", PURPLE)

# ---------------- INPUT SECTION ----------------

input_frame = tk.LabelFrame(
    root,
    text=" Add New Transaction ",
    bg=CARD,
    fg=WHITE,
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)
input_frame.pack(fill="x", padx=25, pady=10)

tk.Label(
    input_frame, text="Description",
    bg=CARD, fg=WHITE
).grid(row=0, column=0, padx=5)

description_entry = tk.Entry(
    input_frame, width=20, font=("Arial", 11)
)
description_entry.grid(row=1, column=0, padx=5, pady=8)

tk.Label(
    input_frame, text="Amount (₹)",
    bg=CARD, fg=WHITE
).grid(row=0, column=1, padx=5)

amount_entry = tk.Entry(
    input_frame, width=12, font=("Arial", 11)
)
amount_entry.grid(row=1, column=1, padx=5, pady=8)

tk.Label(
    input_frame, text="Type",
    bg=CARD, fg=WHITE
).grid(row=0, column=2, padx=5)

type_box = ttk.Combobox(
    input_frame,
    values=["Income", "Expense"],
    state="readonly",
    width=12
)
type_box.set("Expense")
type_box.grid(row=1, column=2, padx=5, pady=8)

tk.Label(
    input_frame, text="Category",
    bg=CARD, fg=WHITE
).grid(row=0, column=3, padx=5)

category_box = ttk.Combobox(
    input_frame,
    values=[
        "Food", "Travel", "Education",
        "Shopping", "Bills", "Salary", "Other"
    ],
    state="readonly",
    width=12
)
category_box.set("Food")
category_box.grid(row=1, column=3, padx=5, pady=8)


# ---------------- TRANSACTION TABLE ----------------

table_frame = tk.Frame(root, bg=CARD)
table_frame.pack(fill="both", expand=True, padx=25, pady=15)

columns = ("Description", "Amount", "Type", "Category", "Date")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=10
)

for col in columns:
    tree.heading(col, text=col)

tree.column("Description", width=190)
tree.column("Amount", width=110)
tree.column("Type", width=100)
tree.column("Category", width=130)
tree.column("Date", width=130)

tree.pack(fill="both", expand=True, padx=10, pady=10)


# ---------------- UPDATE DASHBOARD ----------------

def refresh():
    for item in tree.get_children():
        tree.delete(item)

    total_income = sum(
        t["amount"] for t in transactions
        if t["type"] == "Income"
    )

    total_expense = sum(
        t["amount"] for t in transactions
        if t["type"] == "Expense"
    )

    balance = total_income - total_expense

    income_label.config(
        text=f"₹{total_income:.2f}"
    )

    expense_label.config(
        text=f"₹{total_expense:.2f}"
    )

    balance_label.config(
        text=f"₹{balance:.2f}"
    )

    for index, t in enumerate(transactions):
        tree.insert(
            "",
            "end",
            iid=str(index),
            values=(
                t["description"],
                f'₹{t["amount"]:.2f}',
                t["type"],
                t["category"],
                t["date"]
            )
        )


# ---------------- ADD TRANSACTION ----------------

def add_transaction():
    description = description_entry.get().strip()
    amount_text = amount_entry.get().strip()
    transaction_type = type_box.get()
    category = category_box.get()

    if not description or not amount_text:
        messagebox.showwarning(
            "Missing Details",
            "Please enter description and amount."
        )
        return

    try:
        amount = float(amount_text)

        if amount <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Amount",
            "Enter a valid positive amount."
        )
        return

    transactions.append({
        "description": description,
        "amount": amount,
        "type": transaction_type,
        "category": category,
        "date": datetime.now().strftime("%d-%m-%Y")
    })

    save_data()
    description_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

    refresh()

    messagebox.showinfo(
        "Success",
        "Transaction added successfully!"
    )


# ---------------- DELETE TRANSACTION ----------------

def delete_transaction():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Selection",
            "Please select a transaction."
        )
        return

    index = int(selected[0])

    if messagebox.askyesno(
        "Confirm Delete",
        "Delete this transaction?"
    ):
        del transactions[index]
        save_data()
        refresh()


# ---------------- BUTTONS ----------------

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=12)

tk.Button(
    input_frame,
    text="ADD TRANSACTION",
    bg=PURPLE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    command=add_transaction
).grid(row=1, column=4, padx=10)

tk.Button(
    button_frame,
    text="DELETE SELECTED",
    bg=RED,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=20,
    command=delete_transaction
).pack()

# ---------------- START APPLICATION ----------------

refresh()
root.mainloop()
