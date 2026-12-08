"""
=========================================
Task 3 - Display Expenses
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Display all expenses in a readable format.

Expected output:

No  Category                  Amount

1   Food and Beverage         50000
2   Transportation            20000
3   Entertainment            100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

print("No  Category                  Amount")

for number, expense in enumerate(expenses, start=1):
    category = expense["category"]
    amount = expense["amount"]

    print(f"{number:<4}{category:<26}{amount}")