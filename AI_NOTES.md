# AI_NOTES.md

# AI Usage Notes

## AI Tools Used

- ChatGPT (GPT-5.5)

AI was used as a development assistant to accelerate implementation, explain concepts, and review the project. All generated code was reviewed, tested, and modified before submission.

---

## 1. AI-Generated vs. Self-Written Code

### AI Assistance

AI was used to:

- Generate the initial FastAPI project structure.
- Suggest the Pydantic data model (`Expense`).
- Generate the initial implementations for:
  - Adding an expense
  - Viewing all expenses
  - Filtering expenses by category
  - Calculating total expenses
  - Deleting expenses
- Generate an initial Pytest test suite.
- Help draft the README documentation.

### My Contributions

I independently:

- Created and organized the project structure.
- Set up the Python virtual environment and installed dependencies.
- Configured and ran the FastAPI application.
- Debugged syntax and import errors until the application ran successfully.
- Created the JSON-based storage implementation.
- Verified every API endpoint using the Swagger UI.
- Expanded the test suite from basic tests to comprehensive endpoint coverage.
- Added duplicate expense ID validation.
- Updated the API to return appropriate HTTP status codes and error messages.
- Verified that all tests passed before submission.
- Reviewed and refined the project documentation.

---

## 2. Validation and Changes Made

I did not use AI-generated code without verification.

I validated the project by:

- Running the API locally using Uvicorn.
- Testing every endpoint through the FastAPI Swagger interface.
- Running automated tests with Pytest.
- Fixing import issues related to Python packages.
- Correcting syntax errors introduced during development.
- Improving code readability and project organization.
- Ensuring duplicate expense IDs are rejected.
- Confirming all required assignment features were implemented.

Final verification included:

- Starting the server successfully.
- Running all automated tests successfully.
- Confirming the API behaved as expected for valid and invalid requests.

---

## 3. AI Suggestions Not Used

Some AI suggestions were intentionally not implemented:

### SQLite Database

AI suggested using SQLite for persistent storage.

**Reason:**

The assignment explicitly stated that a database was not required and that local JSON storage was acceptable. Therefore, JSON storage was chosen to keep the solution simple and aligned with the assignment requirements.

### Additional Features

AI suggested adding extra features such as:

- Expense editing
- User authentication
- Pagination
- Advanced search

**Reason:**

These features were outside the assignment scope. I chose to focus on implementing the required functionality well rather than adding unnecessary complexity.

---

## 4. Overall Development Approach

AI was used as a productivity and learning tool rather than a replacement for development.

I reviewed the generated code, made implementation decisions, resolved errors during development, validated the application's behavior through testing, and ensured the final submission met the assignment requirements.