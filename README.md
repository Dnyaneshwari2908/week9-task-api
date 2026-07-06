# Task Management REST API

## Project Description

Task Management REST API is a backend application built using Flask. It allows users to register, log in securely using JWT authentication, and perform CRUD operations on their personal tasks. The project demonstrates REST API development, authentication, database management, and error handling using Python.

---

## Features

- User Registration
- User Login using JWT Authentication
- Create New Tasks
- View All Tasks
- Update Existing Tasks
- Delete Tasks
- SQLite Database
- JSON Responses
- Error Handling
- Protected API Endpoints

---

## Technologies Used

- Python
- Flask
- Flask-JWT-Extended
- Flask-SQLAlchemy
- SQLite
- Postman

---

## Project Structure

```
week9-task-api
│
├── app
│   ├── auth
│   ├── tasks
│   ├── users
│   ├── utils
│   ├── __init__.py
│   ├── models.py
│   └── extensions.py
│
├── docs
├── tests
├── config.py
├── requirements.txt
├── run.py
├── README.md
└── .gitignore
```

---

## Installation

Install required packages

```
pip install -r requirements.txt
```

Run the project

```
python run.py
```

Server starts on

```
http://127.0.0.1:5000
```

---

## API Endpoints

### Authentication

POST /api/auth/register

POST /api/auth/login

### Tasks

POST /api/tasks/

GET /api/tasks/

PUT /api/tasks/<id>

DELETE /api/tasks/<id>

---

## Testing

Use Postman to test all endpoints.

---

## Author

Dnyaneshwari Shinde