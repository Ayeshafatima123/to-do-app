from fastapi.testclient import TestClient
from app.main import app, tasks_db, Task

client = TestClient(app)

def setup_function():
    """Reset the in-memory database before each test"""
    tasks_db.clear()

def test_read_root():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the To-Do API"}

def test_create_task():
    """Test creating a new task"""
    response = client.post("/tasks", json={"description": "Test task"})
    assert response.status_code == 201
    data = response.json()
    assert data["description"] == "Test task"
    assert data["completed"] is False
    assert "id" in data
    assert "created_at" in data

def test_get_tasks():
    """Test getting all tasks"""
    # Create a task first
    client.post("/tasks", json={"description": "Test task"})
    
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["description"] == "Test task"

def test_get_tasks_filtered():
    """Test getting tasks with completion filter"""
    # Create tasks
    response1 = client.post("/tasks", json={"description": "Active task"})
    task1_id = response1.json()["id"]
    
    response2 = client.post("/tasks", json={"description": "Completed task"})
    task2_id = response2.json()["id"]
    
    # Update one task to completed
    client.put(f"/tasks/{task2_id}", json={"completed": True})
    
    # Get only active tasks
    response = client.get("/tasks?completed=false")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["completed"] is False
    
    # Get only completed tasks
    response = client.get("/tasks?completed=true")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["completed"] is True

def test_get_task_by_id():
    """Test getting a specific task by ID"""
    # Create a task
    response = client.post("/tasks", json={"description": "Test task"})
    task_id = response.json()["id"]
    
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["description"] == "Test task"

def test_get_task_by_id_not_found():
    """Test getting a non-existent task"""
    response = client.get("/tasks/non-existent-id")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}

def test_update_task():
    """Test updating a task"""
    # Create a task
    response = client.post("/tasks", json={"description": "Old description"})
    task_id = response.json()["id"]
    
    # Update the task
    response = client.put(f"/tasks/{task_id}", json={
        "description": "New description",
        "completed": True
    })
    
    assert response.status_code == 200
    data = response.json()
    assert data["description"] == "New description"
    assert data["completed"] is True

def test_update_task_not_found():
    """Test updating a non-existent task"""
    response = client.put("/tasks/non-existent-id", json={"completed": True})
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}

def test_delete_task():
    """Test deleting a task"""
    # Create a task
    response = client.post("/tasks", json={"description": "Test task"})
    task_id = response.json()["id"]
    
    # Delete the task
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    
    # Verify the task is gone
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404

def test_delete_task_not_found():
    """Test deleting a non-existent task"""
    response = client.delete("/tasks/non-existent-id")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}

def test_clear_all_tasks():
    """Test clearing all tasks"""
    # Create some tasks
    client.post("/tasks", json={"description": "Task 1"})
    client.post("/tasks", json={"description": "Task 2"})
    
    # Verify they exist
    response = client.get("/tasks")
    assert len(response.json()) == 2
    
    # Clear all tasks
    response = client.delete("/tasks")
    assert response.status_code == 200
    
    # Verify they're gone
    response = client.get("/tasks")
    assert len(response.json()) == 0