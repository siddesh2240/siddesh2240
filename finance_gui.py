import tkinter as tk
from tkinter import messagebox
import json
import os
import matplotlib.pyplot as plt
import csv
from fpdf import FPDF

FILE = "finance_data.json"

# ---------------- DATA ----------------
def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            pass
    return {"income": 0, "expenses": []}

def save():
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

data = load()

# ---------------- LOGIN ----------------
USERNAME = "admin"
PASSWORD = "1234"

def login():
    if entry_user.get() == USERNAME and entry_pass.get() == PASSWORD:
        login_win.destroy()
        open_dashboard()
    else:
        messagebox.showerror("Error", "Invalid Login")

# ---------------- UPDATE ----------------
def update():
    total_exp = sum(e["amount"] for e in data["expenses"])
    balance = data["income"] - total_exp

    lbl_income.config(text=f"💰 Income: ₹{data['income']}")
    lbl_exp.config(text=f"📉 Expenses: ₹{total_exp}")
    lbl_bal.config(text=f"💼 Balance: ₹{balance}")

    listbox.delete(0, tk.END)
    for i, e in enumerate(data["expenses"]):
        listbox.insert(tk.END, f"{i+1}. {e['name']} - ₹{e['amount']}")

# ---------------- FUNCTIONS ----------------
def add_income():
    try:
        amt = float(entry_income.get())
        data["income"] += amt
        save()
        entry_income.delete(0, tk.END)
        update()
    except:
        messagebox.showerror("Error", "Invalid Income")

def add_expense():
    try:
        name = entry_name.get()
        amt = float(entry_expense.get())

        data["expenses"].append({"name": name, "amount": amt})
        save()

        entry_name.delete(0, tk.END)
        entry_expense.delete(0, tk.END)
        update()
    except:
        messagebox.showerror("Error", "Invalid Expense")

def delete_expense():
    try:
        idx = listbox.curselection()[0]
        data["expenses"].pop(idx)
        save()
        update()
    except:
        messagebox.showwarning("Select", "Select item")

def reset_all():
    data["income"] = 0
    data["expenses"] = []
    save()
    update()

# ---------------- CHARTS ----------------
def pie_chart():
    if not data["expenses"]:
        messagebox.showwarning("No Data", "No expenses")
        return

    names = [e["name"] for e in data["expenses"]]
    values = [e["amount"] for e in data["expenses"]]

    plt.pie(values, labels=names, autopct="%1.1f%%")
    plt.title("Expense Pie Chart")
    plt.show()

def bar_chart():
    if not data["expenses"]:
        messagebox.showwarning("No Data", "No expenses")
        return

    names = [e["name"] for e in data["expenses"]]
    values = [e["amount"] for e in data["expenses"]]

    plt.bar(names, values)
    plt.title("Expense Bar Chart")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# ---------------- EXPORT ----------------
def export_csv():
    if not data["expenses"]:
        messagebox.showwarning("No Data", "No expenses")
        return

    with open("finance_report.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Amount"])
        for e in data["expenses"]:
            writer.writerow([e["name"], e["amount"]])

    messagebox.showinfo("Success", "CSV Exported")

def export_pdf():
    if not data["expenses"]:
        messagebox.showwarning("No Data", "No expenses")
        return

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)

    pdf.cell(200, 10, "FINANCE REPORT", ln=True, align="C")
    pdf.ln(10)

    total = 0
    for e in data["expenses"]:
        pdf.cell(200, 10, f"{e['name']} - Rs {e['amount']}", ln=True)
        total += e["amount"]

    pdf.ln(5)
    pdf.cell(200, 10, f"TOTAL: Rs {total}", ln=True)

    pdf.output("finance_report.pdf")

    messagebox.showinfo("Success", "PDF Exported")

# ---------------- DASHBOARD UI ----------------
def open_dashboard():
    global entry_income, entry_name, entry_expense
    global lbl_income, lbl_exp, lbl_bal, listbox

    root = tk.Tk()
    root.title("💰 Finance Dashboard PRO")
    root.geometry("650x750")
    root.config(bg="#0f172a")   # DARK BLUE BACKGROUND

    title = tk.Label(root, text="FINANCE DASHBOARD",
                     font=("Arial", 20, "bold"),
                     bg="#0f172a", fg="#38bdf8")
    title.pack(pady=10)

    # CARDS
    lbl_income = tk.Label(root, font=("Arial", 14),
                          bg="#1e293b", fg="white", width=40)
    lbl_income.pack(pady=5)

    lbl_exp = tk.Label(root, font=("Arial", 14),
                       bg="#1e293b", fg="white", width=40)
    lbl_exp.pack(pady=5)

    lbl_bal = tk.Label(root, font=("Arial", 14, "bold"),
                       bg="#1e293b", fg="#22c55e", width=40)
    lbl_bal.pack(pady=5)

    # INPUT AREA
    tk.Label(root, text="Income", bg="#0f172a", fg="white").pack()
    entry_income = tk.Entry(root, width=30)
    entry_income.pack(pady=3)
    tk.Button(root, text="Add Income",
              bg="#22c55e", fg="white",
              command=add_income).pack(pady=3)

    tk.Label(root, text="Expense Name", bg="#0f172a", fg="white").pack()
    entry_name = tk.Entry(root, width=30)
    entry_name.pack(pady=3)

    tk.Label(root, text="Expense Amount", bg="#0f172a", fg="white").pack()
    entry_expense = tk.Entry(root, width=30)
    entry_expense.pack(pady=3)

    tk.Button(root, text="Add Expense",
              bg="#3b82f6", fg="white",
              command=add_expense).pack(pady=5)

    # LIST
    listbox = tk.Listbox(root, width=50, height=10,
                          bg="#1e293b", fg="white")
    listbox.pack(pady=10)

    # BUTTONS
    tk.Button(root, text="Delete",
              bg="#ef4444", fg="white",
              command=delete_expense).pack(pady=2)

    tk.Button(root, text="Reset All",
              bg="#000000", fg="white",
              command=reset_all).pack(pady=2)

    tk.Button(root, text="Pie Chart",
              bg="#a855f7", fg="white",
              command=pie_chart).pack(pady=2)

    tk.Button(root, text="Bar Chart",
              bg="#f59e0b", fg="black",
              command=bar_chart).pack(pady=2)

    tk.Button(root, text="Export CSV",
              bg="#06b6d4", fg="black",
              command=export_csv).pack(pady=2)

    tk.Button(root, text="Export PDF",
              bg="#10b981", fg="white",
              command=export_pdf).pack(pady=2)

    update()
    root.mainloop()

# ---------------- LOGIN WINDOW ----------------
login_win = tk.Tk()
login_win.title("Login")
login_win.geometry("300x200")
login_win.config(bg="#0f172a")

tk.Label(login_win, text="Username", bg="#0f172a", fg="white").pack()
entry_user = tk.Entry(login_win)
entry_user.pack()

tk.Label(login_win, text="Password", bg="#0f172a", fg="white").pack()
entry_pass = tk.Entry(login_win, show="*")
entry_pass.pack()

tk.Button(login_win, text="Login",
          bg="#22c55e", fg="white",
          command=login).pack(pady=10)

login_win.mainloop()