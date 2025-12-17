"""
Demo script to demonstrate the To-Do API
"""
import httpx
import json

# Base URL for the API
BASE_URL = "http://localhost:8000"

def demo_api():
    print("To-Do API Demo")
    print("=" * 30)
    
    with httpx.Client(base_url=BASE_URL) as client:
        # 1. Get welcome message
        print("\n1. Getting welcome message:")
        response = client.get("/")
        print(f"Response: {response.json()}")
        
        # 2. Create a new task
        print("\n2. Creating a new task:")
        new_task_data = {"description": "Learn FastAPI with uv"}
        response = client.post("/tasks", json=new_task_data)
        task = response.json()
        print(f"Created task: {task}")
        
        task_id = task["id"]
        
        # 3. Get all tasks
        print("\n3. Getting all tasks:")
        response = client.get("/tasks")
        tasks = response.json()
        print(f"Total tasks: {len(tasks)}")
        for t in tasks:
            status = "✓" if t["completed"] else "○"
            print(f"  {status} {t['description']} (ID: {t['id']})")
        
        # 4. Update a task (mark as completed)
        print("\n4. Updating task to mark as completed:")
        update_data = {"completed": True}
        response = client.put(f"/tasks/{task_id}", json=update_data)
        updated_task = response.json()
        print(f"Updated task: {updated_task}")
        
        # 5. Get tasks filtered by completion status
        print("\n5. Getting completed tasks:")
        response = client.get("/tasks", params={"completed": "true"})
        completed_tasks = response.json()
        print(f"Completed tasks: {len(completed_tasks)}")
        for t in completed_tasks:
            print(f"  ✓ {t['description']}")
            
        print("\n5b. Getting active tasks:")
        response = client.get("/tasks", params={"completed": "false"})
        active_tasks = response.json()
        print(f"Active tasks: {len(active_tasks)}")
        for t in active_tasks:
            print(f"  ○ {t['description']}")
        
        # 6. Delete the task
        print(f"\n6. Deleting task with ID {task_id}:")
        response = client.delete(f"/tasks/{task_id}")
        print(f"Response: {response.json()}")
        
        # 7. Verify task was deleted
        print(f"\n7. Verifying task was deleted:")
        try:
            response = client.get(f"/tasks/{task_id}")
        except httpx.HTTPStatusError:
            print("Task was successfully deleted (404 error as expected)")
    
    print("\nDemo completed successfully!")

if __name__ == "__main__":
    demo_api()