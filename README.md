# To-Do App

A comprehensive to-do application with both frontend and backend components, using virtual environments managed by uv.

## Overview

This project consists of two main parts:

1. **Frontend**: A responsive web interface built with HTML, CSS, and JavaScript that communicates with the backend API
2. **Backend**: A FastAPI application with uv for package management and virtual environments

## Features

- Add, view, update, and delete tasks
- Filter tasks by completion status (All, Active, Completed)
- Responsive design that works on desktop and mobile
- RESTful API backend with automatic documentation
- Comprehensive test suite
- Proper virtual environment management with uv

## Project Structure

```
to-do-app/
├── backend/           # FastAPI application
│   ├── app/           # Application code
│   │   ├── main.py    # Main FastAPI app
│   │   └── config.py  # Configuration
│   ├── requirements.txt # Dependencies
│   ├── pyproject.toml # uv configuration
│   ├── run_server.py  # Script to run server
│   ├── setup_venv.py  # Virtual environment setup
│   ├── test_main.py   # Tests
│   └── README.md      # Backend documentation
├── frontend/          # Frontend interface
│   ├── index.html     # Main application page
│   ├── style.css      # Styling
│   ├── script.js      # JavaScript functionality
│   ├── serve_frontend.py # Serve frontend
│   ├── api-documentation.html
│   └── README.md      # Frontend documentation
├── run_app.py         # Main application runner
├── src/               # Original JavaScript to-do implementation
├── specs/             # Specifications
└── history/           # History records
```

## Running the Application

### Using the main application runner (recommended):

1. Install uv:
   ```bash
   pip install uv
   ```

2. Run the application from the main directory:
   ```bash
   python run_app.py
   ```

### Manual setup with virtual environments:

#### Backend (FastAPI + uv)
1. Install uv:
   ```bash
   pip install uv
   ```

2. Navigate to the backend directory:
   ```bash
   cd backend
   ```

3. Create virtual environment and install dependencies:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv sync
   ```

4. Start the backend server:
   ```bash
   uv run run_server.py
   ```
   The backend will be available at `http://localhost:8000`

#### Frontend

1. In a separate terminal, navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Start the frontend server:
   ```bash
   python serve_frontend.py
   ```
   The frontend will be available at `http://localhost:8080`

3. Open your browser to `http://localhost:8080` to use the application

## API Documentation

API documentation is available at:
- `http://localhost:8000/docs` (Swagger UI)
- `http://localhost:8000/redoc` (ReDoc)
- `http://localhost:8080/api-documentation.html` (Frontend docs)

## Architecture

### Backend (Python + FastAPI + uv)
- FastAPI framework for building the API
- Pydantic for request/response validation
- uv for fast package management and virtual environments
- In-memory storage (can be extended with databases)
- CORS support for frontend communication

### Frontend
- Pure HTML/CSS/JavaScript (no external dependencies)
- Fetch API for communicating with the backend
- Responsive design using CSS
- Real-time updates from the backend

## Development

To run backend tests:
```bash
uv run pytest
```

To format backend code:
```bash
uv run black .
```

To lint backend code:
```bash
uv run ruff check .
```

To run the application runner:
```bash
python run_app.py
```

## Virtual Environment Management

The project uses uv for virtual environment management:

- Create environment: `uv venv`
- Install dependencies: `uv sync`
- Run commands in environment: `uv run [command]`
- Add new dependencies: `uv add [package-name]`

## Prerequisites

- Python 3.8+
- uv package manager
- Modern web browser for the frontend

## License

This project is licensed under the MIT License.