"""
Project initialization script for the To-Do App backend
"""
import subprocess
import sys
import os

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

def install_dependencies():
    """Install project dependencies using uv"""
    print("Installing project dependencies...")
    try:
        subprocess.run(["uv", "sync"], check=True)
        print("Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        sys.exit(1)

def run_tests():
    """Run the test suite"""
    print("Running tests...")
    try:
        subprocess.run(["uv", "run", "pytest", "-v"], check=True)
        print("All tests passed!")
    except subprocess.CalledProcessError as e:
        print(f"Tests failed: {e}")
        sys.exit(1)

def main():
    print("To-Do App Backend - Project Initialization")
    print("=" * 50)
    
    # Check if uv is installed
    if not check_uv_installed():
        print("uv is not installed. Installing now...")
        install_uv()
    else:
        print("uv is already installed.")
    
    # Change to the backend directory if needed
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Install dependencies
    install_dependencies()
    
    # Optionally run tests
    response = input("Would you like to run the tests now? (y/n): ")
    if response.lower() in ['y', 'yes']:
        run_tests()
    
    print("\nProject initialized successfully!")
    print("To start the server, run: uv run run_server.py")

if __name__ == "__main__":
    main()