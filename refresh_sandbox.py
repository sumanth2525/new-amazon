"""Refresh sandbox tables from curated data"""
from app.db.connection import get_db_connection

print("=" * 60)
print("SQLForge LiveOps - Sandbox Refresh")
print("=" * 60)
print()
print("Refreshing sandbox tables from curated data...")
print("-" * 60)

try:
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("EXEC dbo.usp_IngestSnapshotToSandbox")
        result = cursor.fetchone()
        conn.commit()
        
        print()
        print("=" * 60)
        print("[SUCCESS] Sandbox tables refreshed!")
        print(f"Result: {result[0] if result else 'Completed'}")
        print()
        print("Sandbox is now ready for SQL practice!")
        print("=" * 60)
        
except Exception as e:
    print()
    print("=" * 60)
    print(f"[ERROR] Sandbox refresh failed: {e}")
    print("=" * 60)

