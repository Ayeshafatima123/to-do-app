"""
Simple HTTP server to serve the to-do app frontend
"""
import http.server
import socketserver
import os
from pathlib import Path

# Directory containing the frontend files
FRONTEND_DIR = Path(__file__).parent

class FrontendHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)

def main():
    port = 8080  # Default port for frontend
    print(
        f"Serving to-do app frontend at http://localhost:{port}")
    print(f"Backend API should be running at http://localhost:8000")
    print("Make sure to start the FastAPI backend first!")
    print("\nPress Ctrl+C to stop the server")
    
    with socketserver.TCPServer(("", port), FrontendHTTPRequestHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == "__main__":
    main()