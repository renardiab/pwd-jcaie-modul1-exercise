"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""

# Bonus Task - Expense Tracker Application

# Bonus Task - Expense Tracker Application

# Bonus Task - Expense Tracker Application

import os

VALID_CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

DATA_DIR = "data"
FILE_PATH = os.path.join(DATA_DIR, "expenses.txt")


def choose_category():
    """Tampilkan kategori bernomor, ulangi sampai valid. Ketik 0 untuk batal."""
    while True:
        print("\nSelect category:")
        for i, cat in enumerate(VALID_CATEGORIES, start=1):
            print(f"  {i}. {cat}")
        print("  0. Cancel")

        choice = input("Category (1-5): ").strip()
        if choice == "0":
            return None
        if choice.isdigit() and 1 <= int(choice) <= len(VALID_CATEGORIES):
            return VALID_CATEGORIES[int(choice) - 1]
        print("Invalid category!")


def add_expense(expenses):
    category = choose_category()
    if category is None:
        print("Cancelled.")
        return

    raw = input("Amount: ").strip().replace(",", "").replace(".", "")
    if not raw.isdigit() or int(raw) <= 0:
        print("Invalid amount! Enter a positive whole number, e.g. 50000.")
        return

    expenses.append({"category": category, "amount": int(raw)})
    print("Expense added successfully!")


def show_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    print(f"\n{'No':<4}{'Category':<28}{'Amount':>15}")
    print("-" * 47)
    for i, e in enumerate(expenses, start=1):
        print(f"{i:<4}{e['category']:<28}{e['amount']:>15,}")


def calculate_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"Total expense: {total:,}")
    return total


def search_expense(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    category = choose_category()
    if category is None:
        print("Cancelled.")
        return

    results = [e for e in expenses if e["category"] == category]
    if not results:
        print(f"No expenses found in '{category}'.")
        return

    print(f"\nFound {len(results)} expense(s) in '{category}':")
    for e in results:
        print(f"- {e['category']}: {e['amount']:,}")
    print(f"Subtotal: {sum(e['amount'] for e in results):,}")


def save_expenses(expenses):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        for e in expenses:
            file.write(f"{e['category']},{e['amount']}\n")
    print(f"Expenses saved to {FILE_PATH}")


def load_expenses():
    expenses = []
    if not os.path.exists(FILE_PATH):
        return expenses
    with open(FILE_PATH, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            try:
                category, amount = line.rsplit(",", 1)
                expenses.append({"category": category, "amount": int(float(amount))})
            except ValueError:
                continue
    return expenses


def print_menu():
    print("\n========== Expense Tracker ==========\n")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Search Expense")
    print("5. Save Expenses")
    print("6. Exit\n")


def main():
    expenses = load_expenses()

    while True:
        print_menu()
        choice = input("Choose: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            calculate_total(expenses)
        elif choice == "4":
            search_expense(expenses)
        elif choice == "5":
            save_expenses(expenses)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()