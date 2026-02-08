# Student Management API (FastAPI)

This is a simple **Student Management REST API** built using **FastAPI** as part of my backend learning journey.

The project implements basic **CRUD operations** (Create, Read, Update, Delete) using **in-memory storage** and **Pydantic models** for data validation.

> ⚠️ This project is for learning purposes and does not use a database yet.

---

## Features

- Add a new student
- Get all students
- Get a student by ID
- Update a student by ID
- Delete a student by ID
- Automatic API documentation using Swagger UI

---

## 🛠 Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn

---

## Project Structure

student-management-api/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md


---

## How to Run the Project

### Install dependencies
```bash
pip install -r requirements.txt
```
# Start the server
```bash
uvicorn main:app --reload
```
# Open API documentation
Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc
