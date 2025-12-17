"""
Main application runner for the To-Do App
This script manages both backend and frontend with proper virtual environment setup
"""
import subprocess
import sys
import os
import threading
import time
from pathlib import Path
import webbrowser

def check_uv_installed():
    """Check if uv is installed"""
    try:
        result = subprocess.run(["uv", "--version"], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def install_uv():
    """Install uv if not already installed"""
    print("Installing uv...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "uv"], check=True)
        print("uv installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error installing uv: {e}")
        sys.exit(1)

def setup_backend():
    """Setup the backend with uv virtual environment"""
    print("Setting up backend...")
    
    backend_dir = Path(__file__).parent / "backend"
    os.chdir(backend_dir)
    
    # Check if virtual environment exists
    venv_exists = (backend_dir / ".venv").exists()
    
    if not venv_exists:
        print("Creating virtual environment for backend...")
        subprocess.run(["uv", "venv"], check=True)
    
    # Install dependencies
    print("Installing backend dependencies...")
    subprocess.run(["uv", "sync"], check=True)
    
    print("Backend setup complete!")
    return backend_dir

def run_backend():
    """Run the backend server"""
    try:
        # Change to backend directory
        backend_dir = Path(__file__).parent / "backend"
        os.chdir(backend_dir)
        
        # Activate the environment and run the server
        result = subprocess.run([
            "uv", "run", "uvicorn", "app.main:app", 
            "--host", "127.0.0.1", "--port", "8000"
        ])
        return result.returncode
    except subprocess.CalledProcessError as e:
        print(f"Error running backend: {e}")
        return 1
    except KeyboardInterrupt:
        print("\nBackend server stopped.")
        return 0

def run_frontend():
    """Run the frontend server"""
    try:
        # Change to frontend directory
        frontend_dir = Path(__file__).parent / "frontend"
        os.chdir(frontend_dir)
        
        # Import and run the frontend server
        sys.path.insert(0, str(frontend_dir))
        from serve_frontend import main as frontend_main
        
        frontend_main()
        return 0
    except ImportError as e:
        print(f"Error importing frontend server: {e}")
        return 1
    except KeyboardInterrupt:
        print("\nFrontend server stopped.")
        return 0

def start_servers():
    """Start both backend and frontend servers"""
    print("Starting To-Do App with uv virtual environments...")
    print("\nMake sure you have uv installed: pip install uv")
    print("Backend will run on http://localhost:8000")
    print("Frontend will run on http://localhost:8080")
    print("App interface will be available at http://localhost:8080")
    
    # Setup backend
    setup_backend()
    
    # Start backend in a separate thread
    backend_thread = threading.Thread(target=run_backend, daemon=True)
    backend_thread.start()
    
    # Wait a moment for backend to start
    time.sleep(3)
    
    # Start frontend
    print("\nStarting frontend server...")
    frontend_result = run_frontend()
    
    return frontend_result

def main():
    print("To-Do App - Full Stack Application")
    print("Using Python FastAPI backend with uv virtual environments")
    print("=" * 55)
    
    # Check if uv is installed
    if not check_uv_installed():
        print("uv is not installed. Installing now...")
        install_uv()
    else:
        print("uv is already installed.")
    
    # Ask user what they want to do
    print("\nOptions:")
    print("1. Start both backend and frontend servers")
    print("2. Just run the setup")
    print("3. Run backend tests")
    print("4. Open application in browser")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        start_servers()
    
    elif choice == "2":
        setup_backend()
        print("\nSetup complete!")
    
    elif choice == "3":
        # Run tests
        backend_dir = Path(__file__).parent / "backend"
        os.chdir(backend_dir)
        subprocess.run(["uv", "run", "pytest", "test_main.py", "-v"])
    
    elif choice == "4":
        # Open the app in browser after checking if servers are running
        print("Opening To-Do App in your default browser...")
        webbrowser.open("http://localhost:8080")
    
    else:
        print("Invalid choice. Please run the script again and select 1-4.")

if __name__ == "__main__":
    main()