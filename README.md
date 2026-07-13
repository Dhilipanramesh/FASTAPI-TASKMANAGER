# FastAPI Task Manager

A simple task management API built with FastAPI and SQLAlchemy.

## Features

- Create tasks
- Retrieve all tasks
- Update a task
- Delete a task

## Requirements

- Python 3.11+ (or compatible)
- FastAPI
- SQLAlchemy
- Uvicorn

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

2. Install dependencies:

   ```powershell
   pip install fastapi sqlalchemy uvicorn
   ```

3. Run the app:
   ```powershell
   uvicorn main:app --reload
   ```

## API Endpoints

- `POST /tasks`
  - Create a new task
  - Request body: `title`, `description`, `status`

- `GET /tasks`
  - Retrieve all tasks

- `PUT /tasks/{task_id}`
  - Update an existing task
  - Request body: `title`, `description`, `status`

- `DELETE /tasks/{task_id}`
  - Delete a task by ID

## Database

The application uses SQLite by default and stores data in `tasks.db`.

## Notes

- The database file is created automatically when the app starts if it does not exist.
- Update `DATABASE_URL` in `database.py` to change the database backend.
