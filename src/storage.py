import json
import os

# Path to the expenses.json file
FILE_PATH = os.path.join(os.path.dirname(__file__), "expenses.json")


# Load all expenses from the JSON file
def load_expenses() -> list:
    with open(FILE_PATH, "r") as file:
        return json.load(file)


# Save all expenses to the JSON file
def save_expenses(expenses: list) -> None:
    with open(FILE_PATH, "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense(expense: dict) -> bool:
    expenses = load_expenses()

    # Check for duplicate ID
    for existing_expense in expenses:
        if existing_expense["id"] == expense["id"]:
            return False

    expenses.append(expense)
    save_expenses(expenses)
    return True


# Get all expenses
def get_all_expenses() -> list:
    return load_expenses()


# Delete an expense by ID
def delete_expense(expense_id: int) -> bool:
    expenses = load_expenses()
    updated_expenses = [expense for expense in expenses if expense["id"] != expense_id]

    if len(updated_expenses) == len(expenses):
        return False

    save_expenses(updated_expenses)
    return True
