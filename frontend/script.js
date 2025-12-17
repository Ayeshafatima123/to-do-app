// To-Do App Frontend for FastAPI Backend

// Configuration - Update this URL to match your backend server
const API_BASE_URL = 'http://localhost:8000';

class TodoApp {
    constructor() {
        this.currentFilter = 'all'; // 'all', 'active', 'completed'
        
        // DOM elements
        this.taskInput = document.getElementById('taskInput');
        this.addTaskBtn = document.getElementById('addTaskBtn');
        this.taskList = document.getElementById('taskList');
        this.filterButtons = document.querySelectorAll('.filter-btn');
        this.statusMessage = document.getElementById('statusMessage');
        
        // Initialize the app
        this.init();
    }
    
    init() {
        // Set up event listeners
        this.addTaskBtn.addEventListener('click', () => this.addTask());
        this.taskInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.addTask();
            }
        });
        
        // Filter buttons
        this.filterButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                this.setFilter(e.target.dataset.filter);
            });
        });
        
        // Load tasks from the API
        this.loadTasks();
    }
    
    async loadTasks() {
        try {
            // Show loading state
            this.taskList.innerHTML = '<li class="loading">Loading tasks...</li>';
            
            // Fetch tasks from the API
            const response = await fetch(`${API_BASE_URL}/tasks`);
            
            if (!response.ok) {
                throw new Error(`API error: ${response.status}`);
            }
            
            const tasks = await response.json();
            
            // Render the tasks
            this.renderTasks(tasks);
        } catch (error) {
            this.taskList.innerHTML = `<li class="error">Error loading tasks: ${error.message}</li>`;
            this.showStatus(`Error loading tasks: ${error.message}`, 'error');
        }
    }
    
    async addTask() {
        const description = this.taskInput.value.trim();
        
        // Validate input
        if (!description) {
            this.showStatus('Please enter a task description', 'error');
            return;
        }
        
        try {
            // Disable button during request
            this.addTaskBtn.disabled = true;
            this.addTaskBtn.textContent = 'Adding...';
            
            // Call the API to create a new task
            const response = await fetch(`${API_BASE_URL}/tasks`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ description })
            });
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Failed to create task');
            }
            
            const newTask = await response.json();
            
            // Clear input
            this.taskInput.value = '';
            
            // Refresh the task list
            this.loadTasks();
            
            this.showStatus('Task added successfully', 'success');
        } catch (error) {
            this.showStatus(`Error adding task: ${error.message}`, 'error');
        } finally {
            // Re-enable button
            this.addTaskBtn.disabled = false;
            this.addTaskBtn.textContent = 'Add Task';
        }
    }
    
    async deleteTask(taskId) {
        try {
            const response = await fetch(`${API_BASE_URL}/tasks/${taskId}`, {
                method: 'DELETE'
            });
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Failed to delete task');
            }
            
            // Refresh the task list
            this.loadTasks();
            
            this.showStatus('Task deleted successfully', 'success');
        } catch (error) {
            this.showStatus(`Error deleting task: ${error.message}`, 'error');
        }
    }
    
    async toggleTaskCompletion(taskId, completed) {
        try {
            const response = await fetch(`${API_BASE_URL}/tasks/${taskId}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ completed: !completed })
            });
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Failed to update task');
            }
            
            const updatedTask = await response.json();
            
            // Refresh the task list
            this.loadTasks();
            
            this.showStatus(`Task ${updatedTask.completed ? 'completed' : 'marked as active'}`, 'success');
        } catch (error) {
            this.showStatus(`Error updating task: ${error.message}`, 'error');
        }
    }
    
    setFilter(filter) {
        this.currentFilter = filter;
        
        // Update active filter button
        this.filterButtons.forEach(button => {
            button.classList.remove('active');
            if (button.dataset.filter === filter) {
                button.classList.add('active');
            }
        });
        
        // Reload tasks to apply filter
        this.loadTasks();
    }
    
    getFilteredTasks(tasks) {
        switch (this.currentFilter) {
            case 'active':
                return tasks.filter(task => !task.completed);
            case 'completed':
                return tasks.filter(task => task.completed);
            default:
                return tasks;
        }
    }
    
    renderTasks(allTasks) {
        // Get filtered tasks
        const tasks = this.getFilteredTasks(allTasks);
        
        // Clear the task list
        this.taskList.innerHTML = '';
        
        // Render each task
        if (tasks.length === 0) {
            this.taskList.innerHTML = '<li class="no-tasks">No tasks found</li>';
            return;
        }
        
        tasks.forEach(task => {
            const li = document.createElement('li');
            li.className = 'task-item';
            li.dataset.id = task.id;
            
            li.innerHTML = `
                <input type="checkbox" class="task-checkbox" ${task.completed ? 'checked' : ''} data-id="${task.id}">
                <span class="task-text ${task.completed ? 'completed' : ''}">${task.description}</span>
                <button class="delete-btn" data-id="${task.id}">Delete</button>
            `;
            
            this.taskList.appendChild(li);
        });
        
        // Add event listeners to the newly created elements
        document.querySelectorAll('.task-checkbox').forEach(checkbox => {
            checkbox.addEventListener('change', (e) => {
                const id = e.target.dataset.id;
                const currentCompleted = e.target.checked;
                this.toggleTaskCompletion(id, currentCompleted);
            });
        });
        
        document.querySelectorAll('.delete-btn').forEach(button => {
            button.addEventListener('click', (e) => {
                const id = e.target.dataset.id;
                if (confirm('Are you sure you want to delete this task?')) {
                    this.deleteTask(id);
                }
            });
        });
    }
    
    showStatus(message, type) {
        // type can be 'success' or 'error'
        this.statusMessage.textContent = message;
        this.statusMessage.className = `status-message ${type}`;
        
        // Auto-hide success messages after 3 seconds
        if (type === 'success') {
            setTimeout(() => {
                this.statusMessage.style.display = 'none';
            }, 3000);
        }
    }
}

// Initialize the app when the DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new TodoApp();
});