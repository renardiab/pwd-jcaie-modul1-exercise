"""
=========================================
Task 8 - Save Expenses to File
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Save all expenses into the following file:

data/expenses.txt

One expense per line.

Example file content:

Food and Beverage,50000
Transportation,20000
Entertainment,100000

After saving the data, display:

Expenses successfully saved.
"""

import os


expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below
folder = "data"
file_path = os.path.join(folder, "expenses.txt")

os.makedirs(folder, exist_ok=True)

with open(file_path, "w") as file:
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        file.write(f"{category},{amount}\n")

print("Expenses successfully saved.")