"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below

valid_categories = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

expenses = []

for i in range(5):
    print(f"\nExpense {i + 1} of 5")
    print("Available categories:")
    for index, category in enumerate(valid_categories, start=1):
        print(f"{index}. {category}")

    while True:
        category_input = input("Enter category: ").strip()

        if category_input in valid_categories:
            category = category_input
            break

        print("Invalid category. Please choose one from the list.")

    while True:
        amount_input = input("Enter amount: ").strip()

        try:
            amount = float(amount_input)
            if amount < 0:
                print("Amount cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    expenses.append({
        "category": category,
        "amount": amount
    })

print("\nRecorded expenses:")
for expense in expenses:
    print(f"Category: {expense['category']}, Amount: {expense['amount']}")

total = sum(expense["amount"] for expense in expenses)
print(f"\nTotal expenses: {total}")