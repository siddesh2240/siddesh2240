import matplotlib.pyplot as plt

categories = ["Food", "Travel", "Shopping"]
amounts = [100, 300, 200]

plt.bar(categories, amounts)
plt.title("Expense Chart")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.show()