# To-Do App Frontend

A frontend interface for the FastAPI To-Do backend application.

## Features

- Clean, responsive user interface
- Add, view, update, and delete tasks
- Filter tasks by completion status
- Real-time interaction with the FastAPI backend
- Visual feedback for user actions

## Project Structure

- `index.html` - Main application page
- `style.css` - Styling for the application
- `script.js` - JavaScript to interact with the API
- `api-documentation.html` - Documentation for the API endpoints
- `serve_frontend.py` - Simple server to serve frontend files

## Running the Application

### Prerequisites
- The FastAPI backend must be running at `http://localhost:8000`
- Python (for the frontend server)

### Steps

1. Start the FastAPI backend (from the backend directory):
   ```bash
   cd ../backend
   uv run run_server.py
   ```

2. In a separate terminal, serve the frontend (from the frontend directory):
   ```bash
   cd frontend
   python serve_frontend.py
   ```

3. Open your browser to `http://localhost:8080`

## API Configuration

The frontend communicates with the FastAPI backend. By default, it connects to `http://localhost:8000`. If your backend is running on a different URL, update the `API_BASE_URL` constant in `script.js`.

## Endpoints Used

- `GET /tasks` - Fetch all tasks
- `POST /tasks` - Create a new task
- `PUT /tasks/{id}` - Update a task
- `DELETE /tasks/{id}` - Delete a task

## Files

- `index.html`: Main application page with the to-do list interface
- `style.css`: CSS styling for the application
- `script.js`: JavaScript to handle all API interactions and UI logic
- `serve_frontend.py`: Python script to serve the frontend files
- `api-documentation.html`: Documentation for the backend API

## Troubleshooting

- If the frontend doesn't load tasks, make sure the backend server is running at the configured URL
- Check browser console for any JavaScript errors
- Verify that CORS isn't blocking requests (the backend should handle this)