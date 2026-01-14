"""Database connection management for SQL Server"""
import pyodbc
from typing import Optional
from contextlib import contextmanager
import logging
from app.config import settings

logger = logging.getLogger(__name__)


def get_connection_string() -> str:
    """Build SQL Server connection string"""
    if settings.SQL_TRUSTED_CONNECTION:
        conn_str = (
            f"DRIVER={{{settings.SQL_DRIVER}}};"
            f"SERVER={settings.SQL_SERVER};"
            f"DATABASE={settings.SQL_DATABASE};"
            f"Trusted_Connection=yes;"
        )
    else:
        conn_str = (
            f"DRIVER={{{settings.SQL_DRIVER}}};"
            f"SERVER={settings.SQL_SERVER};"
            f"DATABASE={settings.SQL_DATABASE};"
            f"UID={settings.SQL_USER};"
            f"PWD={settings.SQL_PASSWORD};"
        )
    return conn_str


@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = None
    try:
        conn_str = get_connection_string()
        conn = pyodbc.connect(conn_str, timeout=30)
        conn.autocommit = False
        yield conn
        conn.commit()
    except Exception as e:
        if conn:
            conn.rollback()
        logger.error(f"Database error: {e}", exc_info=True)
        raise
    finally:
        if conn:
            conn.close()


def test_connection() -> bool:
    """Test database connection"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            cursor.fetchone()
            return True
    except Exception as e:
        logger.error(f"Connection test failed: {e}")
        return False

