from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime
import os

from .config import settings

# Initialize FastAPI app with configuration
app = FastAPI(
    title=settings.app_name,
    description="A simple to-do application API built with FastAPI",
    version=settings.app_version,
    debug=settings.debug,
    docs_url=settings.docs_url,
    redoc_url=settings.redoc_url,
    openapi_url=settings.openapi_url
)

# Add CORS middleware to allow frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class TaskBase(BaseModel):
    description: str

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    description: Optional[str] = None
    completed: Optional[bool] = None

class Task(TaskBase):
    id: str
    completed: bool
    created_at: datetime

# In-memory storage (in a real app, you'd use a database)
tasks_db: List[Task] = []

# Helper function to find a task by ID
def find_task(task_id: str) -> Optional[Task]:
    for task in tasks_db:
        if task.id == task_id:
            return task
    return None

# API Routes
@app.get("/")
def read_root():
    return {"message": "Welcome to the To-Do API"}

@app.get("/tasks", response_model=List[Task])
def get_tasks(
    completed: Optional[bool] = Query(None, description="Filter by completion status")
):
    """
    Get all tasks, with optional filtering by completion status
    """
    if completed is None:
        return tasks_db
    else:
        return [task for task in tasks_db if task.completed == completed]

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: str):
    """
    Get a specific task by ID
    """
    task = find_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: TaskCreate):
    """
    Create a new task
    """
    new_task = Task(
        id=str(uuid.uuid4()),
        description=task.description,
        completed=False,
        created_at=datetime.now()
    )
    tasks_db.append(new_task)
    return new_task

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, task_update: TaskUpdate):
    """
    Update a task by ID
    """
    task = find_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    # Update the task with provided values
    if task_update.description is not None:
        task.description = task_update.description
    if task_update.completed is not None:
        task.completed = task_update.completed

    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: str):
    """
    Delete a task by ID
    """
    global tasks_db
    initial_length = len(tasks_db)
    tasks_db = [task for task in tasks_db if task.id != task_id]

    if len(tasks_db) == initial_length:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"message": "Task deleted successfully"}

@app.delete("/tasks")  # Clear all tasks
def clear_tasks():
    """
    Delete all tasks (useful for testing)
    """
    global tasks_db
    tasks_db.clear()
    return {"message": "All tasks deleted successfully"}


@app.get("/redoc-dark", response_class=HTMLResponse, include_in_schema=False)
def dark_redoc():
    """
    Dark-themed ReDoc page for API documentation
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    redoc_path = os.path.join(current_dir, "redoc_dark.html")

    with open(redoc_path, "r", encoding="utf-8") as file:
        content = file.read()

    # Replace the spec URL placeholder
    content = content.replace("{{ spec_url }}", "/openapi.json")

    return HTMLResponse(content=content)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)