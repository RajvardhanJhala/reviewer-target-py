# Task Manager API

A simple REST API for managing tasks.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   python app.py
   ```

## Endpoints

- `GET /api/tasks` - List all tasks (can filter by `?status=`)
- `POST /api/tasks` - Create a new task
- `GET /api/tasks/<id>` - Get a task by ID
- `PUT /api/tasks/<id>` - Update a task
- `DELETE /api/tasks/<id>` - Delete a task
