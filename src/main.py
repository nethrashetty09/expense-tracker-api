from fastapi import FastAPI, HTTPException
from src.models import Expense
from src.storage import add_expense, get_all_expenses, delete_expense

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A RESTful API for managing personal expenses using FastAPI and local JSON storage.",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"message": "Welcome to Smart Expense Tracker API"}


@app.post("/expenses")
def create_expense(expense: Expense):
    success = add_expense(expense.model_dump(mode="json"))

    if not success:
        raise HTTPException(
            status_code=400, detail="Expense with this ID already exists"
        )

    return {
        "message": "Expense added successfully",
        "expense": expense.model_dump(mode="json"),
    }


@app.get("/expenses")
def view_expenses():
    return get_all_expenses()


@app.get("/expenses/category/{category}")
def filter_by_category(category: str):
    expenses = get_all_expenses()
    return [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]


@app.get("/expenses/total")
def total_expenses():
    expenses = get_all_expenses()
    total = sum(expense["amount"] for expense in expenses)
    return {"total": total}


@app.get("/expenses/total/{category}")
def total_by_category(category: str):
    expenses = get_all_expenses()

    total = sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].lower() == category.lower()
    )

    return {"category": category, "total": total}


@app.delete("/expenses/{expense_id}")
def remove_expense(expense_id: int):
    deleted = delete_expense(expense_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Expense not found")

    return {"message": "Expense deleted successfully"}
