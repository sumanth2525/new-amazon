"""Safe SQL execution for practice queries"""
import logging
import re
import time
from typing import List, Dict, Any, Tuple
from app.db.connection import get_db_connection

logger = logging.getLogger(__name__)


class SQLExecutor:
    """Executes SQL queries safely in sandbox schema"""
    
    # Blocked SQL keywords
    BLOCKED_KEYWORDS = [
        'DROP', 'TRUNCATE', 'ALTER', 'CREATE', 'DELETE', 'INSERT', 'UPDATE',
        'EXEC', 'EXECUTE', 'xp_cmdshell', 'sp_', 'xp_', 'CREATE LOGIN',
        'GRANT', 'REVOKE', 'DENY', 'BACKUP', 'RESTORE', 'SHUTDOWN'
    ]
    
    # Allowed keywords (SELECT and read-only operations)
    ALLOWED_PATTERNS = [
        r'^\s*SELECT\s+',  # SELECT statements
        r'^\s*WITH\s+',    # CTEs
    ]
    
    def __init__(self):
        self.sandbox_schema = "sandbox"
    
    def validate_query(self, query: str) -> Tuple[bool, str]:
        """Validate that query is safe to execute"""
        query_upper = query.upper().strip()
        
        # Check for blocked keywords
        for keyword in self.BLOCKED_KEYWORDS:
            pattern = rf'\b{keyword}\b'
            if re.search(pattern, query_upper, re.IGNORECASE):
                return False, f"Blocked keyword detected: {keyword}"
        
        # Check if it starts with allowed pattern
        is_allowed = any(re.match(pattern, query_upper, re.IGNORECASE) for pattern in self.ALLOWED_PATTERNS)
        if not is_allowed:
            return False, "Only SELECT queries are allowed"
        
        # Check for schema references - redirect to sandbox
        # This is handled in execute_query by replacing schema names
        
        return True, "Query validated"
    
    def execute_query(self, query: str) -> Dict[str, Any]:
        """Execute a SELECT query safely in sandbox"""
        start_time = time.time()
        
        # Validate query
        is_valid, message = self.validate_query(query)
        if not is_valid:
            return {
                "success": False,
                "rows_returned": 0,
                "columns": [],
                "data": [],
                "execution_time_ms": 0,
                "error_message": message,
                "warnings": []
            }
        
        # Redirect schema references to sandbox
        # Replace dbo. with sandbox. for safety
        safe_query = re.sub(r'\bdbo\.', 'sandbox.', query, flags=re.IGNORECASE)
        safe_query = re.sub(r'\bstaging\.', 'sandbox.', safe_query, flags=re.IGNORECASE)
        
        warnings = []
        if safe_query != query:
            warnings.append("Schema references redirected to sandbox")
        
        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                
                # Execute query
                cursor.execute(safe_query)
                
                # Get column names
                columns = [column[0] for column in cursor.description] if cursor.description else []
                
                # Fetch all rows
                rows = cursor.fetchall()
                
                # Convert rows to dictionaries
                data = []
                for row in rows:
                    row_dict = {}
                    for i, col in enumerate(columns):
                        value = row[i]
                        # Convert datetime and other types to strings for JSON
                        if hasattr(value, 'isoformat'):
                            value = value.isoformat()
                        elif value is None:
                            value = None
                        row_dict[col] = value
                    data.append(row_dict)
                
                execution_time = (time.time() - start_time) * 1000
                
                return {
                    "success": True,
                    "rows_returned": len(data),
                    "columns": columns,
                    "data": data,
                    "execution_time_ms": round(execution_time, 2),
                    "error_message": None,
                    "warnings": warnings
                }
        
        except Exception as e:
            execution_time = (time.time() - start_time) * 1000
            logger.error(f"Query execution error: {e}", exc_info=True)
            return {
                "success": False,
                "rows_returned": 0,
                "columns": [],
                "data": [],
                "execution_time_ms": round(execution_time, 2),
                "error_message": str(e),
                "warnings": warnings
            }

