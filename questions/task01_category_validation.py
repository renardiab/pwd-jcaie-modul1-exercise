"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below


valid_categories = [

    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

# Normalisasi agar input tidak sensitif terhadap huruf besar/kecil
valid_lookup = {c.lower() for c in valid_categories}

category = input("Enter an expense category: ").strip()

if category.lower() in valid_lookup:
    print("Category accepted.")
else:
    print("Invalid category!")


