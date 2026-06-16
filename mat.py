import json
import os
from datetime import datetime

FILE = "finance_data.json"


# ---------------- LOAD ----------------
def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return {"income": 0, "expenses": []}
    return {"income": 0, "expenses": []}


# ---------------- SAVE ----------------
def save():
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


data = load()


# ---------------- MAIN LOOP ----------------
while True:
    print("\n--- 💰 FINANCE MANAGER ---")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Balance")
    print("4. View All Expenses")
    print("5. Delete Expense")
    print("6. Reset All Data")
    print("7. Exit")

    choice = input("Enter choice: ")

    # ---------------- ADD INCOME ----------------
    if choice == "1":
        try:
            amt = float(input("Enter income: "))
            data["income"] += amt
            save()
            print("Income added!")
        except:
            print("Invalid input!")

    # ---------------- ADD EXPENSE ----------------
    elif choice == "2":
        try:
            name = input("Expense name: ")
            category = input("Category: ")
            amt = float(input("Amount: "))

            data["expenses"].append({
                "name": name,
                "category": category,
                "amount": amt,
                "date": str(datetime.now().date())
            })

            save()
            print("Expense added!")
        except:
            print("Invalid input!")

    # ---------------- BALANCE ----------------
    elif choice == "3":
        total_exp = sum(e.get("amount", 0) for e in data["expenses"])
        balance = data["income"] - total_exp

        print("\n--- BALANCE ---")
        print("Income:", data["income"])
        print("Expenses:", total_exp)
        print("Balance:", balance)

    # ---------------- VIEW ALL ----------------
    elif choice == "4":
        print("\n--- EXPENSE LIST ---")

        if not data["expenses"]:
            print("No expenses found!")
        else:
            for i, exp in enumerate(data["expenses"]):
                print(
                    f"{i+1}. "
                    f"{exp.get('name','N/A')} | "
                    f"{exp.get('category','N/A')} | "
                    f"{exp.get('amount',0)} | "
                    f"{exp.get('date','N/A')}"
                )

    # ---------------- DELETE ----------------
    elif choice == "5":
        if not data["expenses"]:
            print("No expenses to delete!")
        else:
            for i, exp in enumerate(data["expenses"]):
                print(f"{i+1}. {exp.get('name')} | {exp.get('amount')}")

            try:
                idx = int(input("Enter number to delete: ")) - 1

                if 0 <= idx < len(data["expenses"]):
                    removed = data["expenses"].pop(idx)
                    save()
                    print("Deleted:", removed.get("name"))
                else:
                    print("Invalid number!")
            except:
                print("Enter valid number!")

    # ---------------- RESET ----------------
    elif choice == "6":
        confirm = input("Are you sure? (yes/no): ")

        if confirm.lower() == "yes":
            data = {"income": 0, "expenses": []}
            save()
            print("All data RESET DONE!")
        else:
            print("Cancelled!")

    # ---------------- EXIT ----------------
    elif choice == "7":
        print("Goodbye 👋")
        break

    else:
        print("Wrong choice!")