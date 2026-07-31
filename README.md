# Smart Expense Tracker API

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST-green)
![Pytest](https://img.shields.io/badge/Tests-9%20Passed-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

A RESTful API built with **FastAPI** to manage personal expenses. This project was developed as part of the **Diligent Software Engineering Apprenticeship 2026** take-home assignment.

---

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense
- Input validation using Pydantic
- Duplicate expense ID validation
- Interactive Swagger (OpenAPI) documentation
- Automated testing using Pytest
- Local JSON file storage (no database required)

---

## Technologies Used

- Python 3.11+
- FastAPI
- Uvicorn
- Pydantic
- Pytest
- JSON File Storage

---

## Project Structure

```text
expense-tracker-api/
│
├── README.md
├── AI_NOTES.md
├── LICENSE
├── requirements.txt
├── .gitignore
│
├── screenshots/
│   └── swagger-ui.png
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── storage.py
│   └── expenses.json
│
└── tests/
    ├── __init__.py
    └── test_api.py
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd expense-tracker-api
```

Create a virtual environment:

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Server

Start the FastAPI development server:

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Interactive Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

## API Documentation

After starting the server, open:

```
http://127.0.0.1:8000/docs
```

FastAPI automatically generates interactive Swagger (OpenAPI) documentation for exploring and testing all endpoints.

### Swagger UI

![Swagger UI](screenshots/swagger-ui.png)

---

## Run the Tests

Execute the test suite:

```bash
pytest
```

Expected result:

```
9 passed
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome endpoint |
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | View all expenses |
| GET | `/expenses/category/{category}` | Filter expenses by category |
| GET | `/expenses/total` | Calculate total expenses |
| GET | `/expenses/total/{category}` | Calculate total expenses for a specific category |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

---

## Example Request

**POST** `/expenses`

```json
{
  "id": 1,
  "title": "Groceries",
  "amount": 500,
  "category": "Food",
  "date": "2026-07-31"
}
```

### Successful Response

```json
{
  "message": "Expense added successfully"
}
```

---

## Validation

The API validates:

- Expense ID must be unique.
- Amount must be greater than zero.
- Title cannot be empty.
- Category cannot be empty.
- Date must be a valid date.

Invalid requests return appropriate HTTP status codes and descriptive error messages.

---

## Storage

Expense data is stored locally in:

```
src/expenses.json
```

No external database is required.

---

## Testing

The project includes **9 automated tests** covering:

- Home endpoint
- Add expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense
- Delete a non-existing expense
- Duplicate expense ID validation

---

## Future Improvements

- Update existing expenses
- Search expenses by title
- Monthly expense summary
- Docker support
- Database integration (SQLite or PostgreSQL)
- User authentication and authorization

---

## Author

**Nethra K**

Developed as part of the **Diligent Software Engineering Apprenticeship 2026** take-home assignment.

---

## License

This project is licensed under the **MIT License**.