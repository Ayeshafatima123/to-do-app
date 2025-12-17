# To-Do App with FastAPI

A simple to-do application built with Python and FastAPI, using uv for package management and virtual environments.

## Features

- Add, view, update, and delete tasks
- Mark tasks as completed/incomplete
- Filter tasks by completion status
- RESTful API with automatic OpenAPI documentation

## Requirements

- Python 3.8+
- uv (next-generation Python package installer and resolver)

## Installation with Virtual Environments

1. Install uv:
   ```bash
   pip install uv
   ```

2. Clone this repository and navigate to the backend directory:
   ```bash
   cd to-do-app/backend
   ```

3. Create a virtual environment and install dependencies:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv sync
   ```

4. Alternatively, use the setup script to automate the process:
   ```bash
   python setup_venv.py
   ```

## Running the Application

### Using the setup script (recommended):
```bash
python setup_venv.py
```
Then select option 2 to create the environment, install dependencies, and start the server.

### Using the run script:
```bash
uv run run_server.py
```

### Using Uvicorn directly in the virtual environment:
```bash
uv run uvicorn app.main:app --reload
```

### Using the Python file:
```bash
uv run python -m app.main
```

The API will be available at `http://localhost:8000`

The interactive API documentation will be available at:
- `http://localhost:8000/docs` (Swagger UI)
- `http://localhost:8000/redoc` (ReDoc)

## API Endpoints

### `GET /`
- Returns a welcome message

### `GET /tasks`
- Returns all tasks
- Optional query parameter: `completed` (true/false) to filter by completion status

### `GET /tasks/{task_id}`
- Returns a specific task by ID

### `POST /tasks`
- Creates a new task
- Request body: `{"description": "task description"}`

### `PUT /tasks/{task_id}`
- Updates an existing task
- Request body: `{"description": "new description", "completed": true/false}`

### `DELETE /tasks/{task_id}`
- Deletes a specific task by ID

### `DELETE /tasks`
- Deletes all tasks (useful for testing)

## Example Usage

```bash
# Create a new task
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"description": "Buy groceries"}'

# Get all tasks
curl "http://localhost:8000/tasks"

# Get only completed tasks
curl "http://localhost:8000/tasks?completed=true"

# Update a task
curl -X PUT "http://localhost:8000/tasks/{task_id}" \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Delete a task
curl -X DELETE "http://localhost:8000/tasks/{task_id}"
```

## Development

To run tests:
```bash
uv run pytest
```

To run a specific test file:
```bash
uv run pytest test_main.py
```

To format code with black:
```bash
uv run black .
```

To lint code with ruff:
```bash
uv run ruff check .
```

To run the application in development mode with auto-reload:
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Managing Virtual Environment

### Creating a virtual environment:
```bash
uv venv
```

### Activating the virtual environment:
- Linux/Mac: `source .venv/bin/activate`
- Windows: `.venv\Scripts\activate`

### Deactivating the virtual environment:
```bash
deactivate
```

### Syncing dependencies (installing/updating based on pyproject.toml):
```bash
uv sync
```

### Installing additional packages to the virtual environment:
```bash
uv add [package-name]
```