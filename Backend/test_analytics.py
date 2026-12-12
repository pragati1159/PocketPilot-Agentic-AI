
from analytics.calculations import (
    calculate_summary,
    calculate_category_wise
)

# Sample transaction data for testing
transactions = [
    {"amount": 30000, "type": "income", "category": "Salary"},
    {"amount": 5000, "type": "expense", "category": "Food"},
    {"amount": 3000, "type": "expense", "category": "Shopping"},
    {"amount": 2000, "type": "expense", "category": "Food"}
]

print("Financial Summary:")
print(calculate_summary(transactions))

print("\nCategory-wise Expenses:")
print(calculate_category_wise(transactions))
