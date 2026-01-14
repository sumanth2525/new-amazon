"""Configuration management for SQLForge LiveOps"""
import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # SQL Server Configuration
    SQL_SERVER: str = os.getenv("SQL_SERVER", "localhost\\SQLEXPRESS")
    SQL_DATABASE: str = os.getenv("SQL_DATABASE", "SQLForgeLiveOps")
    SQL_USER: Optional[str] = os.getenv("SQL_USER", None)
    SQL_PASSWORD: Optional[str] = os.getenv("SQL_PASSWORD", None)
    SQL_DRIVER: str = os.getenv("SQL_DRIVER", "ODBC Driver 17 for SQL Server")
    SQL_TRUSTED_CONNECTION: bool = os.getenv("SQL_TRUSTED_CONNECTION", "True").lower() == "true"
    
    # Ingestion Configuration
    INGEST_INTERVAL_SECONDS: int = int(os.getenv("INGEST_INTERVAL_SECONDS", "300"))  # 5 minutes
    API_TIMEOUT_SECONDS: int = int(os.getenv("API_TIMEOUT_SECONDS", "30"))
    MAX_RETRIES: int = int(os.getenv("MAX_RETRIES", "3"))
    RETRY_BACKOFF_FACTOR: float = float(os.getenv("RETRY_BACKOFF_FACTOR", "2.0"))
    
    # API Configuration
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    ADMIN_KEY: Optional[str] = os.getenv("ADMIN_KEY", None)
    
    # Frontend Configuration
    FRONTEND_URL: str = os.getenv("FRONTEND_URL", "http://localhost:5173")
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

