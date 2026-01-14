"""Main ingestion orchestration"""
import asyncio
import logging
import json
import uuid
from datetime import datetime
from typing import List, Dict, Any, Optional
from app.db.connection import get_db_connection
from app.models.domain import SourceSystem, IngestRun, IngestRunDetail
from app.ingest.source_clients import CLIENTS
from app.ingest.data_parser import DataParser

logger = logging.getLogger(__name__)


class IngestRunner:
    """Orchestrates data ingestion from all sources"""
    
    def __init__(self):
        self.run_id = None
        self.run_start_time = None
    
    async def run_ingestion(self, sources: Optional[List[str]] = None, force_refresh: bool = False) -> str:
        """Run ingestion for specified sources"""
        self.run_id = str(uuid.uuid4())
        self.run_start_time = datetime.utcnow()
        
        # Create ingest run record
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO audit.IngestRuns 
                (RunId, RunStartTime, Status, TotalEndpoints, CreatedBy)
                VALUES (?, ?, 'running', 0, 'system')
            """, self.run_id, self.run_start_time)
            conn.commit()
        
        # Determine which sources to ingest
        sources_to_ingest = sources if sources else list(SourceSystem)
        
        total_endpoints = 0
        successful = 0
        failed = 0
        total_rows_fetched = 0
        total_rows_inserted = 0
        
        try:
            # DummyJSON endpoints
            if "DummyJSON" in sources_to_ingest or not sources:
                total_endpoints += 3
                result = await self._ingest_dummyjson()
                successful += result["successful"]
                failed += result["failed"]
                total_rows_fetched += result["rows_fetched"]
                total_rows_inserted += result["rows_inserted"]
            
            # FakeStore endpoints
            if "FakeStore" in sources_to_ingest or not sources:
                total_endpoints += 3
                result = await self._ingest_fakestore()
                successful += result["successful"]
                failed += result["failed"]
                total_rows_fetched += result["rows_fetched"]
                total_rows_inserted += result["rows_inserted"]
            
            # RandomUser
            if "RandomUser" in sources_to_ingest or not sources:
                total_endpoints += 1
                result = await self._ingest_randomuser()
                successful += result["successful"]
                failed += result["failed"]
                total_rows_fetched += result["rows_fetched"]
                total_rows_inserted += result["rows_inserted"]
            
            # JSONPlaceholder
            if "JSONPlaceholder" in sources_to_ingest or not sources:
                total_endpoints += 3
                result = await self._ingest_jsonplaceholder()
                successful += result["successful"]
                failed += result["failed"]
                total_rows_fetched += result["rows_fetched"]
                total_rows_inserted += result["rows_inserted"]
            
            # ReqRes
            if "ReqRes" in sources_to_ingest or not sources:
                total_endpoints += 1
                result = await self._ingest_reqres()
                successful += result["successful"]
                failed += result["failed"]
                total_rows_fetched += result["rows_fetched"]
                total_rows_inserted += result["rows_inserted"]
            
            # FakerAPI
            if "FakerAPI" in sources_to_ingest or not sources:
                total_endpoints += 1
                result = await self._ingest_fakerapi()
                successful += result["successful"]
                failed += result["failed"]
                total_rows_fetched += result["rows_fetched"]
                total_rows_inserted += result["rows_inserted"]
            
            # Update run status
            status = "completed" if failed == 0 else "partial" if successful > 0 else "failed"
            run_end_time = datetime.utcnow()
            
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE audit.IngestRuns
                    SET RunEndTime = ?, Status = ?, TotalEndpoints = ?,
                        SuccessfulEndpoints = ?, FailedEndpoints = ?,
                        TotalRowsFetched = ?, TotalRowsInserted = ?
                    WHERE RunId = ?
                """, run_end_time, status, total_endpoints, successful, failed,
                    total_rows_fetched, total_rows_inserted, self.run_id)
                conn.commit()
            
            logger.info(f"Ingestion run {self.run_id} completed: {status}")
            return self.run_id
        
        except Exception as e:
            logger.error(f"Ingestion run {self.run_id} failed: {e}", exc_info=True)
            run_end_time = datetime.utcnow()
            
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE audit.IngestRuns
                    SET RunEndTime = ?, Status = 'failed', ErrorMessage = ?
                    WHERE RunId = ?
                """, run_end_time, str(e), self.run_id)
                conn.commit()
            
            raise
    
    async def _ingest_dummyjson(self) -> Dict[str, Any]:
        """Ingest from DummyJSON"""
        client = CLIENTS[SourceSystem.DUMMY_JSON]
        batch_id = str(uuid.uuid4())
        results = {"successful": 0, "failed": 0, "rows_fetched": 0, "rows_inserted": 0}
        
        # Fetch users
        try:
            data = await client.fetch_users(0, 30)
            users = data.get("users", [])
            rows_inserted = self._save_to_staging("DummyUsers", SourceSystem.DUMMY_JSON, 
                                                       "https://dummyjson.com/users", users, batch_id)
            results["successful"] += 1
            results["rows_fetched"] += len(users)
            results["rows_inserted"] += rows_inserted
        except Exception as e:
            logger.error(f"DummyJSON users failed: {e}")
            results["failed"] += 1
        
        # Fetch products
        try:
            data = await client.fetch_products(0, 30)
            products = data.get("products", [])
            rows_inserted = self._save_to_staging("DummyProducts", SourceSystem.DUMMY_JSON,
                                                       "https://dummyjson.com/products", products, batch_id)
            results["successful"] += 1
            results["rows_fetched"] += len(products)
            results["rows_inserted"] += rows_inserted
        except Exception as e:
            logger.error(f"DummyJSON products failed: {e}")
            results["failed"] += 1
        
        # Fetch carts
        try:
            data = await client.fetch_carts(0, 30)
            carts = data.get("carts", [])
            rows_inserted = self._save_to_staging("DummyCarts", SourceSystem.DUMMY_JSON,
                                                       "https://dummyjson.com/carts", carts, batch_id)
            results["successful"] += 1
            results["rows_fetched"] += len(carts)
            results["rows_inserted"] += rows_inserted
        except Exception as e:
            logger.error(f"DummyJSON carts failed: {e}")
            results["failed"] += 1
        
        return results
    
    async def _ingest_fakestore(self) -> Dict[str, Any]:
        """Ingest from FakeStore"""
        client = CLIENTS[SourceSystem.FAKE_STORE]
        batch_id = str(uuid.uuid4())
        results = {"successful": 0, "failed": 0, "rows_fetched": 0, "rows_inserted": 0}
        
        endpoints = [
            ("FakeUsers", "https://fakestoreapi.com/users", client.fetch_users),
            ("FakeProducts", "https://fakestoreapi.com/products", client.fetch_products),
            ("FakeOrders", "https://fakestoreapi.com/orders", client.fetch_orders),
        ]
        
        for table_name, endpoint_url, fetch_func in endpoints:
            try:
                data = await fetch_func()
                items = data if isinstance(data, list) else [data]
                rows_inserted = self._save_to_staging(table_name, SourceSystem.FAKE_STORE,
                                                           endpoint_url, items, batch_id)
                results["successful"] += 1
                results["rows_fetched"] += len(items)
                results["rows_inserted"] += rows_inserted
            except Exception as e:
                logger.error(f"FakeStore {table_name} failed: {e}")
                results["failed"] += 1
        
        return results
    
    async def _ingest_randomuser(self) -> Dict[str, Any]:
        """Ingest from RandomUser"""
        client = CLIENTS[SourceSystem.RANDOM_USER]
        batch_id = str(uuid.uuid4())
        results = {"successful": 0, "failed": 0, "rows_fetched": 0, "rows_inserted": 0}
        
        try:
            data = await client.fetch_users(100)
            users = data.get("results", [])
            rows_inserted = self._save_to_staging("RandomUsers", SourceSystem.RANDOM_USER,
                                                       "https://randomuser.me/api/", users, batch_id)
            results["successful"] += 1
            results["rows_fetched"] += len(users)
            results["rows_inserted"] += rows_inserted
        except Exception as e:
            logger.error(f"RandomUser failed: {e}")
            results["failed"] += 1
        
        return results
    
    async def _ingest_jsonplaceholder(self) -> Dict[str, Any]:
        """Ingest from JSONPlaceholder"""
        client = CLIENTS[SourceSystem.JSON_PLACEHOLDER]
        batch_id = str(uuid.uuid4())
        results = {"successful": 0, "failed": 0, "rows_fetched": 0, "rows_inserted": 0}
        
        endpoints = [
            ("JPH_Users", "https://jsonplaceholder.typicode.com/users", client.fetch_users),
            ("JPH_Posts", "https://jsonplaceholder.typicode.com/posts", client.fetch_posts),
            ("JPH_Comments", "https://jsonplaceholder.typicode.com/comments", client.fetch_comments),
        ]
        
        for table_name, endpoint_url, fetch_func in endpoints:
            try:
                data = await fetch_func()
                items = data if isinstance(data, list) else [data]
                rows_inserted = self._save_to_staging(table_name, SourceSystem.JSON_PLACEHOLDER,
                                                           endpoint_url, items, batch_id)
                results["successful"] += 1
                results["rows_fetched"] += len(items)
                results["rows_inserted"] += rows_inserted
            except Exception as e:
                logger.error(f"JSONPlaceholder {table_name} failed: {e}")
                results["failed"] += 1
        
        return results
    
    async def _ingest_reqres(self) -> Dict[str, Any]:
        """Ingest from ReqRes"""
        client = CLIENTS[SourceSystem.REQRES]
        batch_id = str(uuid.uuid4())
        results = {"successful": 0, "failed": 0, "rows_fetched": 0, "rows_inserted": 0}
        
        try:
            data = await client.fetch_users(1)
            users = data.get("data", [])
            rows_inserted = self._save_to_staging("ReqRes_Users", SourceSystem.REQRES,
                                                       "https://reqres.in/api/users", users, batch_id)
            results["successful"] += 1
            results["rows_fetched"] += len(users)
            results["rows_inserted"] += rows_inserted
        except Exception as e:
            logger.error(f"ReqRes failed: {e}")
            results["failed"] += 1
        
        return results
    
    async def _ingest_fakerapi(self) -> Dict[str, Any]:
        """Ingest from FakerAPI"""
        client = CLIENTS[SourceSystem.FAKER_API]
        batch_id = str(uuid.uuid4())
        results = {"successful": 0, "failed": 0, "rows_fetched": 0, "rows_inserted": 0}
        
        try:
            data = await client.fetch_persons(100)
            persons = data.get("data", [])
            rows_inserted = self._save_to_staging("Faker_Persons", SourceSystem.FAKER_API,
                                                       "https://fakerapi.it/api/v1/persons", persons, batch_id)
            results["successful"] += 1
            results["rows_fetched"] += len(persons)
            results["rows_inserted"] += rows_inserted
        except Exception as e:
            logger.error(f"FakerAPI failed: {e}")
            results["failed"] += 1
        
        return results
    
    def _save_to_staging(self, table_name: str, source_system: SourceSystem,
                              endpoint: str, items: List[Dict], batch_id: str) -> int:
        """Save items to staging table"""
        rows_inserted = 0
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            for item in items:
                try:
                    # Get source record ID
                    source_record_id = str(item.get("id", item.get("_id", uuid.uuid4())))
                    raw_json = json.dumps(item)
                    
                    # Insert into staging
                    cursor.execute(f"""
                        INSERT INTO staging.{table_name}
                        (RawJson, FetchedAt, SnapshotBatchId, SourceRecordId)
                        VALUES (?, GETUTCDATE(), ?, ?)
                    """, raw_json, batch_id, source_record_id)
                    
                    # Save to RawEvents
                    cursor.execute("""
                        INSERT INTO audit.RawEvents
                        (RunId, SourceSystem, Endpoint, ResponseJson, FetchedAt, StatusCode)
                        VALUES (?, ?, ?, ?, GETUTCDATE(), 200)
                    """, self.run_id, source_system.value, endpoint, raw_json)
                    
                    rows_inserted += 1
                except Exception as e:
                    logger.error(f"Error saving item to {table_name}: {e}")
                    continue
            
            conn.commit()
        
        return rows_inserted

