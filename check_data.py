"""Check data in database tables"""
from app.db.connection import get_db_connection
from app.config import settings

print("=" * 60)
print("SQLForge LiveOps - Data Status Check")
print("=" * 60)
print()

with get_db_connection() as conn:
    cursor = conn.cursor()
    
    # Check staging tables
    print("STAGING TABLES (Raw API Data):")
    print("-" * 60)
    staging_tables = [
        'DummyUsers', 'DummyProducts', 'DummyCarts',
        'FakeUsers', 'FakeProducts', 'FakeOrders',
        'RandomUsers', 'JPH_Users', 'JPH_Posts', 'JPH_Comments',
        'ReqRes_Users', 'Faker_Persons'
    ]
    
    total_staging = 0
    for table in staging_tables:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM staging.{table}")
            count = cursor.fetchone()[0]
            total_staging += count
            status = "[OK]" if count > 0 else "[EMPTY]"
            print(f"  {status} staging.{table}: {count:,} rows")
        except Exception as e:
            print(f"  [ERROR] staging.{table}: {str(e)[:50]}")
    
    print(f"\n  Total staging rows: {total_staging:,}")
    print()
    
    # Check curated tables
    print("CURATED TABLES (Business Data):")
    print("-" * 60)
    curated_tables = [
        ('Customers', 'dbo'),
        ('Addresses', 'dbo'),
        ('Products', 'dbo'),
        ('Orders', 'dbo'),
        ('OrderItems', 'dbo'),
        ('Posts', 'dbo'),
        ('Comments', 'dbo'),
    ]
    
    total_curated = 0
    for table, schema in curated_tables:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {schema}.{table}")
            count = cursor.fetchone()[0]
            total_curated += count
            status = "[OK]" if count > 0 else "[EMPTY]"
            print(f"  {status} {schema}.{table}: {count:,} rows")
        except Exception as e:
            print(f"  [ERROR] {schema}.{table}: {str(e)[:50]}")
    
    print(f"\n  Total curated rows: {total_curated:,}")
    print()
    
    # Check sandbox tables
    print("SANDBOX TABLES (For SQL Practice):")
    print("-" * 60)
    sandbox_tables = ['Customers', 'Products', 'Orders', 'OrderItems', 'Posts', 'Comments']
    
    total_sandbox = 0
    for table in sandbox_tables:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM sandbox.{table}")
            count = cursor.fetchone()[0]
            total_sandbox += count
            status = "[OK]" if count > 0 else "[EMPTY]"
            print(f"  {status} sandbox.{table}: {count:,} rows")
        except Exception as e:
            print(f"  [ERROR] sandbox.{table}: {str(e)[:50]}")
    
    print(f"\n  Total sandbox rows: {total_sandbox:,}")
    print()
    
    # Check ingestion runs
    print("INGESTION HISTORY:")
    print("-" * 60)
    cursor.execute("""
        SELECT TOP 5 
            RunStartTime, Status, TotalRowsFetched, TotalRowsInserted
        FROM audit.IngestRuns
        ORDER BY RunStartTime DESC
    """)
    
    runs = cursor.fetchall()
    if runs:
        print("  Recent ingestion runs:")
        for run in runs:
            print(f"    - {run[0]}: {run[1]} | Fetched: {run[2]:,} | Inserted: {run[3]:,}")
    else:
        print("  [INFO] No ingestion runs yet")
        print("  [ACTION] Run: python trigger_ingestion.py")
    
    print()
    print("=" * 60)
    
    # Summary
    if total_staging == 0:
        print("\n[ACTION REQUIRED]")
        print("  No data in staging tables yet.")
        print("  Run: python trigger_ingestion.py")
    elif total_curated == 0:
        print("\n[INFO]")
        print("  Data is in staging, but not yet in curated tables.")
        print("  This is normal - ETL process will move data.")
    elif total_sandbox == 0:
        print("\n[ACTION REQUIRED]")
        print("  Curated data exists, but sandbox needs refresh.")
        print("  In SSMS run: EXEC dbo.usp_IngestSnapshotToSandbox;")
    else:
        print("\n[SUCCESS]")
        print("  Data is available in all tables!")
        print("  You can start practicing SQL!")
    
    print("=" * 60)

