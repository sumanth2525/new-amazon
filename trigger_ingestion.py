"""Trigger data ingestion from all APIs"""
import asyncio
import sys
from app.ingest.ingest_runner import IngestRunner

async def main():
    print("=" * 60)
    print("SQLForge LiveOps - Data Ingestion")
    print("=" * 60)
    print()
    print("This will fetch data from multiple APIs:")
    print("  - DummyJSON (users, products, carts)")
    print("  - FakeStore (users, products, orders)")
    print("  - RandomUser (random profiles)")
    print("  - JSONPlaceholder (users, posts, comments)")
    print("  - ReqRes (users)")
    print("  - FakerAPI (persons)")
    print()
    print("Starting ingestion...")
    print("-" * 60)
    
    try:
        runner = IngestRunner()
        run_id = await runner.run_ingestion()
        
        print()
        print("=" * 60)
        print("[SUCCESS] Ingestion completed!")
        print(f"Run ID: {run_id}")
        print()
        print("Data has been saved to staging tables.")
        print("Next: Transform staging data to curated tables.")
        print("=" * 60)
        
        return 0
    except Exception as e:
        print()
        print("=" * 60)
        print(f"[ERROR] Ingestion failed: {e}")
        print()
        print("Check the error message above for details.")
        print("Common issues:")
        print("  - Network connectivity")
        print("  - API endpoints may be down")
        print("  - Check audit.Errors table for details")
        print("=" * 60)
        return 1

if __name__ == "__main__":
    sys.exit(asyncio.run(main()))

