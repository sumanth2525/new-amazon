"""Test SQL Server database connection"""
import sys
from app.db.connection import test_connection, get_connection_string
from app.config import settings

def main():
    print("=" * 60)
    print("SQLForge LiveOps - Database Connection Test")
    print("=" * 60)
    print()
    
    print("Configuration:")
    print(f"  Server: {settings.SQL_SERVER}")
    print(f"  Database: {settings.SQL_DATABASE}")
    print(f"  Driver: {settings.SQL_DRIVER}")
    print(f"  Trusted Connection: {settings.SQL_TRUSTED_CONNECTION}")
    if settings.SQL_USER:
        print(f"  User: {settings.SQL_USER}")
    print()
    
    print("Testing connection...")
    print("-" * 60)
    
    try:
        if test_connection():
            print("[SUCCESS] Database connection successful!")
            print()
            
            # Try to check if database exists
            try:
                from app.db.connection import get_db_connection
                with get_db_connection() as conn:
                    cursor = conn.cursor()
                    
                    # Check if database exists
                    cursor.execute("""
                        SELECT name FROM sys.databases WHERE name = ?
                    """, settings.SQL_DATABASE)
                    db_exists = cursor.fetchone()
                    
                    if db_exists:
                        print(f"[OK] Database '{settings.SQL_DATABASE}' exists")
                        
                        # Check if schemas exist
                        cursor.execute("""
                            SELECT name FROM sys.schemas 
                            WHERE name IN ('staging', 'audit', 'sandbox')
                            ORDER BY name
                        """)
                        schemas = [row[0] for row in cursor.fetchall()]
                        
                        if schemas:
                            print(f"[OK] Found schemas: {', '.join(schemas)}")
                        else:
                            print("[WARNING] Schemas not found. Run sql/01_create_schemas.sql")
                        
                        # Check if tables exist
                        cursor.execute("""
                            SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES
                            WHERE TABLE_SCHEMA IN ('dbo', 'staging', 'audit', 'sandbox')
                        """)
                        table_count = cursor.fetchone()[0]
                        print(f"[OK] Found {table_count} tables")
                        
                        if table_count == 0:
                            print("[WARNING] No tables found. Run sql/02_create_tables.sql")
                        
                    else:
                        print(f"[ERROR] Database '{settings.SQL_DATABASE}' does not exist!")
                        print("   Please run sql/01_create_schemas.sql to create it.")
                        
            except Exception as e:
                print(f"[WARNING] Could not check database details: {e}")
            
            print()
            print("=" * 60)
            return 0
        else:
            print("[FAILED] Could not connect to database")
            print()
            print("Troubleshooting:")
            print("  1. Verify SQL Server is running")
            print("  2. Check server name: " + settings.SQL_SERVER)
            print("  3. Verify database exists: " + settings.SQL_DATABASE)
            print("  4. Check ODBC driver is installed")
            print()
            print("=" * 60)
            return 1
            
    except Exception as e:
        print(f"[ERROR] {e}")
        print()
        print("Connection string (hidden password):")
        conn_str = get_connection_string()
        if settings.SQL_PASSWORD:
            conn_str = conn_str.replace(settings.SQL_PASSWORD, "***")
        print(f"  {conn_str}")
        print()
        print("=" * 60)
        return 1

if __name__ == "__main__":
    sys.exit(main())

