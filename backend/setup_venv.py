"""
Setup script to create and manage the virtual environment using uv
"""
import subprocess
import sys
import os
from pathlib import Path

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

def create_venv():
    """Create a virtual environment using uv"""
    print("Creating virtual environment with uv...")
    try:
        subprocess.run(["uv", "venv"], check=True)
        print("Virtual environment created successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error creating virtual environment: {e}")
        sys.exit(1)

def install_dependencies():
    """Install project dependencies using uv in the virtual environment"""
    print("Installing project dependencies in the virtual environment...")
    try:
        # Use uv sync to install dependencies from pyproject.toml
        subprocess.run(["uv", "sync"], check=True)
        print("Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        sys.exit(1)

def run_server():
    """Run the FastAPI server"""
    print("Starting the FastAPI server...")
    try:
        subprocess.run(["uv", "run", "python", "-m", "app.main"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running server: {e}")
        sys.exit(1)

def run_tests():
    """Run the test suite"""
    print("Running tests...")
    try:
        subprocess.run(["uv", "run", "pytest", "test_main.py", "-v"], check=True)
        print("All tests passed!")
    except subprocess.CalledProcessError as e:
        print(f"Tests failed: {e}")
        sys.exit(1)

def main():
    print("To-Do App Backend - Virtual Environment Setup with uv")
    print("=" * 55)
    
    # Check if uv is installed
    if not check_uv_installed():
        print("uv is not installed. Installing now...")
        install_uv()
    else:
        print("uv is already installed.")
    
    # Change to the backend directory
    backend_dir = Path(__file__).parent
    os.chdir(backend_dir)
    print(f"Working in directory: {backend_dir}")
    
    # Ask user what they want to do
    print("\nOptions:")
    print("1. Create virtual environment and install dependencies")
    print("2. Create virtual environment, install dependencies, and start server")
    print("3. Run tests")
    print("4. Just run the server")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        create_venv()
        install_dependencies()
        print("\nVirtual environment setup complete!")
        print("To activate the environment, run: source .venv/bin/activate (Linux/Mac) or .venv\\Scripts\\activate (Windows)")
        print("Then you can run the server with: uv run python -m app.main")
    
    elif choice == "2":
        create_venv()
        install_dependencies()
        run_server()
    
    elif choice == "3":
        run_tests()
    
    elif choice == "4":
        run_server()
    
    else:
        print("Invalid choice. Please run the script again and select 1-4.")

if __name__ == "__main__":
    main()