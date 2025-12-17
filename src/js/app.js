// To-Do App JavaScript

// Task model class
class Task {
    constructor(description) {
        this.id = Date.now().toString(); // Simple ID generation
        this.description = description;
        this.completed = false;
        this.createdAt = new Date();
    }
}

// Main application class
class TodoApp {
    constructor() {
        this.tasks = [];
        this.currentFilter = 'all'; // 'all', 'active', 'completed'
        
        // DOM elements
        this.taskInput = document.getElementById('taskInput');
        this.addTaskBtn = document.getElementById('addTaskBtn');
        this.taskList = document.getElementById('taskList');
        this.filterButtons = document.querySelectorAll('.filter-btn');
        
        // Initialize the app
        this.init();
    }
    
    init() {
        // Load tasks from localStorage
        this.loadTasks();
        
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
        
        // Render initial task list
        this.renderTasks();
    }
    
    addTask() {
        const description = this.taskInput.value.trim();
        
        // Validate input
        if (!description) {
            alert('Please enter a task description');
            return;
        }
        
        // Create new task
        const task = new Task(description);
        this.tasks.push(task);
        
        // Clear input
        this.taskInput.value = '';
        
        // Save and render
        this.saveTasks();
        this.renderTasks();
    }
    
    deleteTask(id) {
        this.tasks = this.tasks.filter(task => task.id !== id);
        this.saveTasks();
        this.renderTasks();
    }
    
    toggleTaskCompletion(id) {
        const task = this.tasks.find(task => task.id === id);
        if (task) {
            task.completed = !task.completed;
            this.saveTasks();
            this.renderTasks();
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
        
        this.renderTasks();
    }
    
    getFilteredTasks() {
        switch (this.currentFilter) {
            case 'active':
                return this.tasks.filter(task => !task.completed);
            case 'completed':
                return this.tasks.filter(task => task.completed);
            default:
                return this.tasks;
        }
    }
    
    renderTasks() {
        // Clear the task list
        this.taskList.innerHTML = '';
        
        // Get filtered tasks
        const filteredTasks = this.getFilteredTasks();
        
        // Render each task
        filteredTasks.forEach(task => {
            const li = document.createElement('li');
            li.className = 'task-item';
            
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
                this.toggleTaskCompletion(id);
            });
        });
        
        document.querySelectorAll('.delete-btn').forEach(button => {
            button.addEventListener('click', (e) => {
                const id = e.target.dataset.id;
                this.deleteTask(id);
            });
        });
    }
    
    saveTasks() {
        localStorage.setItem('todoTasks', JSON.stringify(this.tasks));
    }
    
    loadTasks() {
        const savedTasks = localStorage.getItem('todoTasks');
        if (savedTasks) {
            try {
                this.tasks = JSON.parse(savedTasks).map(task => {
                    const newTask = new Task(task.description);
                    newTask.id = task.id;
                    newTask.completed = task.completed;
                    newTask.createdAt = new Date(task.createdAt);
                    return newTask;
                });
            } catch (e) {
                console.error('Error loading tasks from localStorage:', e);
                this.tasks = [];
            }
        }
    }
}

// Initialize the app when the DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new TodoApp();
});