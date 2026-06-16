import tkinter as tk
from tkinter import messagebox
import json, os, csv
import matplotlib.pyplot as plt
from fpdf import FPDF

FILE = "finance_data.json"

# ---------------- LOAD DATA ----------------
def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                data = json.load(f)

            return {
                "income": float(data.get("income", 0)),
                "expenses": [
                    {"name": str(e["name"]), "amount": float(e["amount"])}
                    for e in data.get("expenses", [])
                ]
            }
        except:
            pass

    return {"income": 0.0, "expenses": []}

def save():
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

data = load()

# ---------------- LOGIN ----------------
USER = "admin"
PASS = "1234"

def login():
    if ent_user.get() == USER and ent_pass.get() == PASS:
        login_win.destroy()
        open_app()
    else:
        messagebox.showerror("Login Failed", "Wrong Username / Password")

# ---------------- AI ENGINE ----------------
def ai_engine():
    total = sum(i["amount"] for i in data["expenses"])
    income = data["income"]

    if income == 0:
        return "💡 Add income to start AI analysis"

    ratio = (total / income) * 100

    if ratio > 80:
        return "🚨 ALERT: High spending detected"
    elif ratio > 50:
        return "⚠ Moderate spending level"
    else:
        return "✅ Financial health is GOOD"

# ---------------- REFRESH UI ----------------
def refresh():
    total = sum(i["amount"] for i in data["expenses"])
    balance = data["income"] - total

    lbl_income.config(text=f"₹ {data['income']}")
    lbl_exp.config(text=f"₹ {total}")
    lbl_bal.config(text=f"₹ {balance}")
    lbl_ai.config(text=ai_engine())

    listbox.delete(0, tk.END)
    for i in data["expenses"]:
        listbox.insert(tk.END, f"{i['name']}  →  ₹{i['amount']}")

# ---------------- FUNCTIONS ----------------
def add_income():
    try:
        data["income"] += float(ent_income.get())
        ent_income.delete(0, tk.END)
        save()
        refresh()
    except:
        messagebox.showerror("Error", "Invalid income")

def add_expense():
    try:
        data["expenses"].append({
            "name": ent_desc.get(),
            "amount": float(ent_amount.get())
        })
        ent_desc.delete(0, tk.END)
        ent_amount.delete(0, tk.END)
        save()
        refresh()
    except:
        messagebox.showerror("Error", "Invalid expense")

def delete_item():
    try:
        idx = listbox.curselection()[0]
        data["expenses"].pop(idx)
        save()
        refresh()
    except:
        messagebox.showwarning("Select item first")

def reset_all():
    data["income"] = 0
    data["expenses"] = []
    save()
    refresh()

# ---------------- BEAUTIFUL BAR CHART ----------------
def bar_chart():
    names = [i["name"] for i in data["expenses"]]
    values = [i["amount"] for i in data["expenses"]]

    if not values:
        return messagebox.showwarning("No Data", "Add expenses first")

    plt.figure(figsize=(8, 4), facecolor="#0b1220")

    bars = plt.bar(
        names,
        values,
        color=["#a855f7", "#38bdf8", "#22c55e", "#f97316", "#ef4444"]
    )

    plt.title("📊 Expense Breakdown", color="white", fontsize=14, fontweight="bold")
    plt.xticks(rotation=30, color="white")
    plt.yticks(color="white")

    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2,
                 h,
                 f"{int(h)}",
                 ha='center',
                 va='bottom',
                 color="white")

    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()

# ---------------- BEAUTIFUL PIE CHART ----------------
def pie_chart():
    names = [i["name"] for i in data["expenses"]]
    values = [i["amount"] for i in data["expenses"]]

    if not values:
        return messagebox.showwarning("No Data", "Add expenses first")

    plt.figure(figsize=(6, 6), facecolor="#0b1220")

    colors = ["#a855f7", "#38bdf8", "#22c55e", "#f97316", "#ef4444"]

    plt.pie(
        values,
        labels=names,
        autopct="%1.1f%%",
        startangle=140,
        colors=colors,
        textprops={"color": "white"}
    )

    plt.title("🥧 Expense Distribution", color="white", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()

# ---------------- CSV EXPORT ----------------
def export_csv():
    with open("report.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Name", "Amount"])
        for i in data["expenses"]:
            w.writerow([i["name"], i["amount"]])

    messagebox.showinfo("Success", "CSV Exported")

# ---------------- PDF EXPORT ----------------
def export_pdf():
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, "FINANCE REPORT", ln=True, align="C")

    pdf.ln(5)
    pdf.set_font("Arial", "", 12)

    total = 0
    for i in data["expenses"]:
        pdf.cell(200, 10, f"{i['name']} - Rs {i['amount']}", ln=True)
        total += i["amount"]

    pdf.ln(5)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(200, 10, f"TOTAL = Rs {total}", ln=True)

    pdf.output("report.pdf")
    messagebox.showinfo("Success", "PDF Created")

# ---------------- MAIN APP (PHONEPE STYLE PRO) ----------------
def open_app():
    global ent_income, ent_desc, ent_amount
    global lbl_income, lbl_exp, lbl_bal, listbox, lbl_ai

    root = tk.Tk()
    root.title("💜 Finance PRO MAX")
    root.geometry("900x750")
    root.config(bg="#0b1220")

    tk.Label(root,
             text="FINANCE DASHBOARD PRO",
             font=("Arial", 22, "bold"),
             bg="#0b1220",
             fg="#a855f7").pack(pady=10)

    # AI BOX
    lbl_ai = tk.Label(root,
                      text="AI ENGINE",
                      font=("Arial", 12, "bold"),
                      bg="#1e293b",
                      fg="white",
                      width=70,
                      height=2)
    lbl_ai.pack(pady=10)

    # CARDS
    frame = tk.Frame(root, bg="#0b1220")
    frame.pack()

    def card(txt, color):
        return tk.Label(frame,
                        text=txt,
                        bg="#1e293b",
                        fg=color,
                        font=("Arial", 14, "bold"),
                        width=18,
                        height=2)

    lbl_income = card("₹0", "#22c55e")
    lbl_income.grid(row=0, column=0, padx=10)

    lbl_exp = card("₹0", "#f97316")
    lbl_exp.grid(row=0, column=1, padx=10)

    lbl_bal = card("₹0", "#38bdf8")
    lbl_bal.grid(row=0, column=2, padx=10)

    # INPUT
    inp = tk.Frame(root, bg="#0b1220")
    inp.pack(pady=15)

    ent_income = tk.Entry(inp, width=15)
    ent_income.grid(row=0, column=0)

    tk.Button(inp, text="Income", bg="#22c55e", fg="white",
              command=add_income).grid(row=0, column=1)

    ent_desc = tk.Entry(inp, width=25)
    ent_desc.grid(row=1, column=0)

    ent_amount = tk.Entry(inp, width=15)
    ent_amount.grid(row=1, column=1)

    tk.Button(inp, text="Add Expense", bg="#3b82f6", fg="white",
              command=add_expense).grid(row=1, column=2)

    # LIST
    listbox = tk.Listbox(root,
                         width=85,
                         height=12,
                         bg="#1e293b",
                         fg="white",
                         font=("Arial", 11))
    listbox.pack(pady=10)

    # BUTTONS
    btn = tk.Frame(root, bg="#0b1220")
    btn.pack()

    tk.Button(btn, text="Delete", bg="red", fg="white",
              command=delete_item).grid(row=0, column=0)

    tk.Button(btn, text="Reset", bg="black", fg="white",
              command=reset_all).grid(row=0, column=1)

    tk.Button(btn, text="Bar", bg="#a855f7",
              command=bar_chart).grid(row=0, column=2)

    tk.Button(btn, text="Pie", bg="#f59e0b",
              command=pie_chart).grid(row=0, column=3)

    tk.Button(btn, text="CSV", bg="#06b6d4",
              command=export_csv).grid(row=0, column=4)

    tk.Button(btn, text="PDF", bg="#10b981",
              command=export_pdf).grid(row=0, column=5)

    refresh()
    root.mainloop()

# ---------------- LOGIN UI ----------------
login_win = tk.Tk()
login_win.title("Login")
login_win.geometry("350x300")
login_win.config(bg="#0b1220")

tk.Label(login_win,
         text="FINANCE LOGIN",
         font=("Arial", 16, "bold"),
         bg="#0b1220",
         fg="#a855f7").pack(pady=10)

ent_user = tk.Entry(login_win)
ent_user.pack(pady=5)

ent_pass = tk.Entry(login_win, show="*")
ent_pass.pack(pady=5)

tk.Button(login_win,
          text="LOGIN",
          bg="#a855f7",
          fg="white",
          font=("Arial", 12, "bold"),
          command=login).pack(pady=15)

login_win.mainloop()

data = load()