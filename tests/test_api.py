from fastapi.testclient import TestClient
from src.main import app
import json
import os

client = TestClient(app)

FILE_PATH = os.path.join(os.path.dirname(__file__), "..", "src", "expenses.json")


def setup_function():
    """Reset the JSON file before each test."""
    with open(FILE_PATH, "w") as file:
        json.dump([], file)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Smart Expense Tracker API"}


def test_add_expense():
    expense = {
        "id": 1,
        "title": "Groceries",
        "amount": 500,
        "category": "Food",
        "date": "2026-07-31",
    }

    response = client.post("/expenses", json=expense)

    assert response.status_code == 200
    assert response.json()["message"] == "Expense added successfully"


def test_get_all_expenses():
    expense = {
        "id": 1,
        "title": "Groceries",
        "amount": 500,
        "category": "Food",
        "date": "2026-07-31",
    }

    client.post("/expenses", json=expense)

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_by_category():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Pizza",
            "amount": 300,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "id": 2,
            "title": "Bus",
            "amount": 100,
            "category": "Travel",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses/category/Food")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["category"] == "Food"


def test_total_expenses():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Food",
            "amount": 500,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "id": 2,
            "title": "Travel",
            "amount": 300,
            "category": "Travel",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses/total")

    assert response.status_code == 200
    assert response.json()["total"] == 800


def test_total_by_category():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Food",
            "amount": 500,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "id": 2,
            "title": "Burger",
            "amount": 200,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses/total/Food")

    assert response.status_code == 200
    assert response.json()["total"] == 700


def test_delete_expense():
    client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Food",
            "amount": 500,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    response = client.delete("/expenses/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Expense deleted successfully"


def test_delete_non_existing_expense():
    response = client.delete("/expenses/100")

    assert response.status_code == 404
    assert response.json()["detail"] == "Expense not found"


def test_duplicate_expense_id():
    expense = {
        "id": 1,
        "title": "Groceries",
        "amount": 500,
        "category": "Food",
        "date": "2026-07-31",
    }

    # First request should succeed
    response1 = client.post("/expenses", json=expense)
    assert response1.status_code == 200

    # Second request with the same ID should fail
    response2 = client.post("/expenses", json=expense)
    assert response2.status_code == 400
    assert response2.json()["detail"] == "Expense with this ID already exists"
