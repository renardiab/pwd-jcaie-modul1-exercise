"""
=========================================
Task 4 - Calculate Total Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Calculate the total amount of all expenses.

Expected output:

Total Expense: Rp170000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

total_expense = sum(expense["amount"] for expense in expenses)

print(f"Total Expense: Rp{total_expense}")