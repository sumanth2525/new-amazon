"""Verify database setup is complete"""
from app.db.connection import get_db_connection
from app.config import settings

print("=" * 60)
print("SQLForge LiveOps - Setup Verification")
print("=" * 60)
print()

with get_db_connection() as conn:
    cursor = conn.cursor()
    
    # Check key tables
    print("Checking key tables...")
    tables_to_check = [
        ('dbo', 'Customers'),
        ('dbo', 'Products'),
        ('dbo', 'Orders'),
        ('staging', 'DummyUsers'),
        ('audit', 'IngestRuns'),
        ('sandbox', 'Customers'),
    ]
    
    for schema, table in tables_to_check:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {schema}.{table}")
            count = cursor.fetchone()[0]
            print(f"  [OK] {schema}.{table}: {count} rows")
        except Exception as e:
            print(f"  [MISSING] {schema}.{table}: {str(e)[:50]}")
    
    print()
    
    # Check stored procedures
    print("Checking stored procedures...")
    cursor.execute("""
        SELECT name FROM sys.procedures 
        WHERE schema_id = SCHEMA_ID('dbo')
        AND name LIKE 'usp_%'
    """)
    procs = [row[0] for row in cursor.fetchall()]
    if procs:
        print(f"  [OK] Found {len(procs)} stored procedures")
        for proc in procs:
            print(f"      - {proc}")
    else:
        print("  [WARNING] No stored procedures found")
    
    print()
    
    # Check views
    print("Checking views...")
    cursor.execute("""
        SELECT name FROM sys.views 
        WHERE schema_id = SCHEMA_ID('dbo')
        AND name LIKE 'vw_%'
    """)
    views = [row[0] for row in cursor.fetchall()]
    if views:
        print(f"  [OK] Found {len(views)} views")
    else:
        print("  [WARNING] No views found")
    
    print()
    
    # Check sandbox tables
    print("Checking sandbox tables...")
    cursor.execute("""
        SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = 'sandbox'
    """)
    sandbox_count = cursor.fetchone()[0]
    
    if sandbox_count > 0:
        print(f"  [OK] Sandbox has {sandbox_count} tables")
        print("  [INFO] Sandbox is ready for SQL practice!")
    else:
        print("  [WARNING] Sandbox tables not initialized")
        print("  [ACTION] Run: EXEC dbo.usp_IngestSnapshotToSandbox;")
    
    print()
    print("=" * 60)
    print("Setup verification complete!")
    print()
    print("Next steps:")
    print("  1. Start backend: uvicorn app.main:app --reload")
    print("  2. Start frontend: cd frontend && python -m http.server 8080")
    print("  3. Open browser: http://localhost:8080")
    if sandbox_count == 0:
        print("  4. Initialize sandbox: EXEC dbo.usp_IngestSnapshotToSandbox;")
    print("=" * 60)

