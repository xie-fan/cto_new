"""Application settings using Pydantic BaseSettings"""
from pathlib import Path
from typing import Optional
from pydantic import ConfigDict
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration using Pydantic Settings"""

    model_config = ConfigDict(env_file=".env", case_sensitive=False)

    # App
    app_name: str = "Arknights Logistics Skills API"
    app_version: str = "1.0.0"
    debug: bool = False

    # Uvicorn
    host: str = "0.0.0.0"
    port: int = 8000

    # Archive and paths
    archive_root_path: Optional[str] = None
    playwright_executable_path: Optional[str] = None
    nginx_template_location: Optional[str] = None

    # Database Configuration
    db_type: str = "mongodb"

    # MySQL Configuration (if db_type=mysql)
    mysql_host: str = "localhost"
    mysql_port: int = 3306
    mysql_user: str = "root"
    mysql_password: str = ""
    mysql_database: str = "arknights"

    # MongoDB Configuration (if db_type=mongodb)
    mongodb_uri: str = "mongodb://localhost:27017/"
    mongodb_database: str = "arknights"

    # Scraper Configuration
    request_delay: float = 1.0
    user_agent: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"


def get_settings() -> Settings:
    """Get application settings singleton"""
    return Settings()
