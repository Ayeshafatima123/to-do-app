"""
Configuration settings for the To-Do App
"""

import os
from typing import Optional

# Application settings
class Settings:
    app_name: str = "To-Do API"
    app_version: str = "1.0.0"
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))
    database_url: Optional[str] = os.getenv("DATABASE_URL")
    
    # API settings
    api_prefix: str = "/api/v1"
    docs_url: str = "/docs"
    redoc_url: str = "/redoc"
    openapi_url: str = "/openapi.json"

# Create settings instance
settings = Settings()