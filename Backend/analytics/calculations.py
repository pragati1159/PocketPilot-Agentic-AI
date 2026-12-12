
def calculate_summary(transactions):
    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        amount = float(transaction["amount"])

        if transaction["type"] == "income":
            total_income += amount

        elif transaction["type"] == "expense":
            total_expenses += amount

    savings = total_income - total_expenses

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "savings": savings
    }


def calculate_category_wise(transactions):
    categories = {}

    for transaction in transactions:
        if transaction["type"] == "expense":
            category = transaction["category"]
            amount = float(transaction["amount"])

            categories[category] = categories.get(category, 0) + amount

    return categories
