"""FastAPI main application"""
from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from typing import Optional, List
from datetime import datetime

from app.config import settings
from app.db.connection import test_connection
from app.models.schemas import (
    HealthResponse, IngestStatusResponse, IngestRunResponse, IngestRunDetailResponse,
    LogEntryResponse, DataQualityIssueResponse, CustomerResponse, ProductResponse,
    OrderResponse, SQLTaskResponse, SQLExecutionRequest, SQLExecutionResponse,
    SchemaTableResponse, IngestTriggerRequest
)
from app.ingest.ingest_runner import IngestRunner
from app.services.practice_engine import PracticeEngine
from app.services.sql_executor import SQLExecutor
from app.scheduler import start_scheduler, stop_scheduler

logging.basicConfig(level=getattr(logging, settings.LOG_LEVEL))
logger = logging.getLogger(__name__)

app = FastAPI(
    title="SQLForge LiveOps API",
    description="Real-time API → SQL Server → Practice like a pro",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
practice_engine = PracticeEngine()
sql_executor = SQLExecutor()
ingest_runner = IngestRunner()


def verify_admin_key(x_admin_key: Optional[str] = Header(None)) -> bool:
    """Verify admin key for write operations"""
    if settings.ADMIN_KEY and x_admin_key != settings.ADMIN_KEY:
        raise HTTPException(status_code=403, detail="Invalid admin key")
    return True


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    db_connected = test_connection()
    return HealthResponse(
        status="ok" if db_connected else "degraded",
        database_connected=db_connected,
        timestamp=datetime.utcnow()
    )


@app.post("/ingest/run")
async def trigger_ingestion(
    request: IngestTriggerRequest,
    _: bool = Depends(verify_admin_key)
):
    """Trigger manual ingestion run"""
    try:
        run_id = await ingest_runner.run_ingestion(
            sources=request.sources,
            force_refresh=request.force_refresh
        )
        return {"run_id": run_id, "status": "started"}
    except Exception as e:
        logger.error(f"Ingestion trigger failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/ingest/status", response_model=IngestStatusResponse)
async def get_ingestion_status():
    """Get latest ingestion run status"""
    try:
        from app.db.connection import get_db_connection
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Get latest run
            cursor.execute("""
                SELECT TOP 1 RunId, RunStartTime, RunEndTime, Status,
                       TotalEndpoints, SuccessfulEndpoints, FailedEndpoints,
                       TotalRowsFetched, TotalRowsInserted, ErrorMessage
                FROM audit.IngestRuns
                ORDER BY RunStartTime DESC
            """)
            row = cursor.fetchone()
            
            latest_run = None
            if row:
                latest_run = IngestRunResponse(
                    run_id=str(row[0]),
                    run_start_time=row[1],
                    run_end_time=row[2],
                    status=row[3],
                    total_endpoints=row[4],
                    successful_endpoints=row[5],
                    failed_endpoints=row[6],
                    total_rows_fetched=row[7],
                    total_rows_inserted=row[8],
                    error_message=row[9]
                )
            
            # Get endpoint details
            if latest_run:
                cursor.execute("""
                    SELECT DetailId, RunId, SourceSystem, Endpoint, Status,
                           RowsFetched, RowsInserted, RowsUpdated, RowsRejected,
                           StartTime, EndTime, DurationSeconds, ErrorMessage
                    FROM audit.IngestRunDetails
                    WHERE RunId = ?
                    ORDER BY StartTime DESC
                """, latest_run.run_id)
                
                details = []
                for row in cursor.fetchall():
                    details.append(IngestRunDetailResponse(
                        detail_id=row[0],
                        run_id=str(row[1]),
                        source_system=row[2],
                        endpoint=row[3],
                        status=row[4],
                        rows_fetched=row[5],
                        rows_inserted=row[6],
                        rows_updated=row[7],
                        rows_rejected=row[8],
                        start_time=row[9],
                        end_time=row[10],
                        duration_seconds=row[11],
                        error_message=row[12]
                    ))
                
                return IngestStatusResponse(
                    latest_run=latest_run,
                    endpoint_details=details
                )
            
            return IngestStatusResponse(latest_run=None, endpoint_details=[])
    
    except Exception as e:
        logger.error(f"Error getting ingestion status: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/logs", response_model=List[LogEntryResponse])
async def get_logs(limit: int = 100, offset: int = 0):
    """Get paginated audit logs"""
    try:
        from app.db.connection import get_db_connection
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT TOP ? RunId, SourceSystem, Endpoint, Status,
                       RowsFetched, RowsInserted, ErrorMessage, StartTime
                FROM audit.IngestRunDetails
                ORDER BY StartTime DESC
                OFFSET ? ROWS
            """, limit, offset)
            
            logs = []
            for row in cursor.fetchall():
                logs.append(LogEntryResponse(
                    run_id=str(row[0]) if row[0] else None,
                    source_system=row[1],
                    endpoint=row[2],
                    status=row[3],
                    rows_fetched=row[4],
                    rows_inserted=row[5],
                    error_message=row[6],
                    timestamp=row[7]
                ))
            
            return logs
    
    except Exception as e:
        logger.error(f"Error getting logs: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/customers", response_model=List[CustomerResponse])
async def get_customers(limit: int = 100, offset: int = 0):
    """Get customers with pagination"""
    try:
        from app.db.connection import get_db_connection
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT TOP ? CustomerId, Email, FirstName, LastName, Phone,
                       DateOfBirth, Gender, Username, Website, CompanyName,
                       JobTitle, ImageUrl, CreatedAt, UpdatedAt, SourceSystem, SourceRecordId
                FROM dbo.Customers
                WHERE IsActive = 1 AND SoftDeletedAt IS NULL
                ORDER BY CreatedAt DESC
                OFFSET ? ROWS
            """, limit, offset)
            
            customers = []
            for row in cursor.fetchall():
                customers.append(CustomerResponse(
                    customer_id=row[0],
                    email=row[1],
                    first_name=row[2],
                    last_name=row[3],
                    phone=row[4],
                    date_of_birth=str(row[5]) if row[5] else None,
                    gender=row[6],
                    username=row[7],
                    website=row[8],
                    company_name=row[9],
                    job_title=row[10],
                    image_url=row[11],
                    created_at=row[12],
                    updated_at=row[13],
                    source_system=row[14],
                    source_record_id=row[15]
                ))
            
            return customers
    
    except Exception as e:
        logger.error(f"Error getting customers: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/products", response_model=List[ProductResponse])
async def get_products(limit: int = 100, offset: int = 0):
    """Get products with pagination"""
    try:
        from app.db.connection import get_db_connection
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT TOP ? ProductId, Title, Description, Price, Category,
                       Brand, ImageUrl, Rating, Stock, SKU,
                       CreatedAt, UpdatedAt, SourceSystem, SourceRecordId
                FROM dbo.Products
                WHERE IsActive = 1 AND SoftDeletedAt IS NULL
                ORDER BY CreatedAt DESC
                OFFSET ? ROWS
            """, limit, offset)
            
            products = []
            for row in cursor.fetchall():
                products.append(ProductResponse(
                    product_id=row[0],
                    title=row[1],
                    description=row[2],
                    price=float(row[3]),
                    category=row[4],
                    brand=row[5],
                    image_url=row[6],
                    rating=float(row[7]) if row[7] else None,
                    stock=row[8],
                    sku=row[9],
                    created_at=row[10],
                    updated_at=row[11],
                    source_system=row[12],
                    source_record_id=row[13]
                ))
            
            return products
    
    except Exception as e:
        logger.error(f"Error getting products: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/orders", response_model=List[OrderResponse])
async def get_orders(limit: int = 100, offset: int = 0):
    """Get orders with pagination"""
    try:
        from app.db.connection import get_db_connection
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT TOP ? OrderId, CustomerId, OrderDate, TotalAmount, Status,
                       ShippingAddressId, CreatedAt, UpdatedAt, SourceSystem, SourceRecordId
                FROM dbo.Orders
                WHERE IsActive = 1 AND SoftDeletedAt IS NULL
                ORDER BY OrderDate DESC
                OFFSET ? ROWS
            """, limit, offset)
            
            orders = []
            for row in cursor.fetchall():
                orders.append(OrderResponse(
                    order_id=row[0],
                    customer_id=row[1],
                    order_date=row[2],
                    total_amount=float(row[3]),
                    status=row[4],
                    shipping_address_id=row[5],
                    created_at=row[6],
                    updated_at=row[7],
                    source_system=row[8],
                    source_record_id=row[9]
                ))
            
            return orders
    
    except Exception as e:
        logger.error(f"Error getting orders: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/practice/tasks", response_model=List[SQLTaskResponse])
async def get_practice_tasks(level: Optional[int] = None):
    """Get SQL practice tasks"""
    try:
        tasks = practice_engine.get_tasks(level=level)
        return tasks
    except Exception as e:
        logger.error(f"Error getting practice tasks: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/practice/submit", response_model=SQLExecutionResponse)
async def submit_sql_query(request: SQLExecutionRequest):
    """Submit and execute SQL query safely"""
    try:
        result = sql_executor.execute_query(request.query)
        return SQLExecutionResponse(**result)
    except Exception as e:
        logger.error(f"Error executing SQL: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/admin/sandbox/refresh")
async def refresh_sandbox(_: bool = Depends(verify_admin_key)):
    """Refresh sandbox tables from curated data"""
    try:
        from app.db.connection import get_db_connection
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("EXEC dbo.usp_IngestSnapshotToSandbox")
            conn.commit()
        
        return {"status": "success", "message": "Sandbox tables refreshed"}
    except Exception as e:
        logger.error(f"Error refreshing sandbox: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/schema", response_model=List[SchemaTableResponse])
async def get_schema():
    """Get database schema information"""
    try:
        from app.db.connection import get_db_connection
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT 
                    t.TABLE_SCHEMA,
                    t.TABLE_NAME,
                    c.COLUMN_NAME,
                    c.DATA_TYPE,
                    c.IS_NULLABLE,
                    c.CHARACTER_MAXIMUM_LENGTH
                FROM INFORMATION_SCHEMA.TABLES t
                INNER JOIN INFORMATION_SCHEMA.COLUMNS c ON t.TABLE_NAME = c.TABLE_NAME
                WHERE t.TABLE_SCHEMA IN ('dbo', 'sandbox', 'staging', 'audit')
                ORDER BY t.TABLE_SCHEMA, t.TABLE_NAME, c.ORDINAL_POSITION
            """)
            
            tables = {}
            for row in cursor.fetchall():
                schema_name = row[0]
                table_name = row[1]
                key = f"{schema_name}.{table_name}"
                
                if key not in tables:
                    tables[key] = {
                        "schema_name": schema_name,
                        "table_name": table_name,
                        "columns": []
                    }
                
                tables[key]["columns"].append({
                    "name": row[2],
                    "data_type": row[3],
                    "is_nullable": row[4],
                    "max_length": row[5]
                })
            
            return [SchemaTableResponse(**t) for t in tables.values()]
    
    except Exception as e:
        logger.error(f"Error getting schema: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.on_event("startup")
async def startup_event():
    """Start background scheduler on startup"""
    start_scheduler()
    logger.info("Application started with scheduler")


@app.on_event("shutdown")
async def shutdown_event():
    """Stop scheduler on shutdown"""
    stop_scheduler()
    logger.info("Application shutdown")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.API_HOST, port=settings.API_PORT)

