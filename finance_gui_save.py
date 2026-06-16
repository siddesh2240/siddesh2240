import tkinter as tk
from tkinter import messagebox
import json
import os
import matplotlib.pyplot as plt

FILE = "finance_data.json"


def load_data():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            pass

    return {"income": 0, "expenses": []}


def save_data():
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


data = load_data()


def add_income():
    try:
        amt = float(entry_income.get())

        data["income"] += amt
        save_data()

        entry_income.delete(0, tk.END)

        messagebox.showinfo("Success", "Income Added!")
    except:
        messagebox.showerror("Error", "Enter valid income amount")


def add_expense():
    try:
        name = entry_name.get()
        amt = float(entry_expense.get())

        if name == "":
            messagebox.showerror("Error", "Enter expense name")
            return

        data["expenses"].append({
            "name": name,
            "amount": amt
        })

        save_data()

        entry_name.delete(0, tk.END)
        entry_expense.delete(0, tk.END)

        messagebox.showinfo("Success", "Expense Added!")

    except:
        messagebox.showerror("Error", "Enter valid expense amount")


def show_balance():
    total_expense = sum(exp["amount"] for exp in data["expenses"])
    balance = data["income"] - total_expense

    messagebox.showinfo(
        "Balance",
        f"Total Income: ₹{data['income']}\n"
        f"Total Expense: ₹{total_expense}\n"
        f"Balance: ₹{balance}"
    )


def show_chart():
    if len(data["expenses"]) == 0:
        messagebox.showwarning("No Data", "No expenses available")
        return

    names = [exp["name"] for exp in data["expenses"]]
    amounts = [exp["amount"] for exp in data["expenses"]]

    plt.figure(figsize=(7, 4))
    plt.bar(names, amounts)
    plt.title("Expense Analysis")
    plt.xlabel("Expense")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.show()


# GUI
root = tk.Tk()
root.title("Finance Manager")
root.geometry("450x350")

tk.Label(root, text="Income Amount").pack(pady=5)
entry_income = tk.Entry(root)
entry_income.pack()

tk.Button(root, text="Add Income", command=add_income).pack(pady=5)

tk.Label(root, text="Expense Name").pack(pady=5)
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Expense Amount").pack(pady=5)
entry_expense = tk.Entry(root)
entry_expense.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)

tk.Button(root, text="Show Balance", command=show_balance).pack(pady=10)

tk.Button(root, text="Show Chart", command=show_chart).pack(pady=5)

root.mainloop()