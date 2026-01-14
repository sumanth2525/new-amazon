"""Pydantic models for API requests/responses"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class IngestStatus(str, Enum):
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    PARTIAL = "partial"


class Severity(str, Enum):
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


class IngestRunResponse(BaseModel):
    run_id: str
    run_start_time: datetime
    run_end_time: Optional[datetime]
    status: IngestStatus
    total_endpoints: int
    successful_endpoints: int
    failed_endpoints: int
    total_rows_fetched: int
    total_rows_inserted: int
    error_message: Optional[str] = None


class IngestRunDetailResponse(BaseModel):
    detail_id: int
    run_id: str
    source_system: str
    endpoint: str
    status: str
    rows_fetched: int
    rows_inserted: int
    rows_updated: int
    rows_rejected: int
    start_time: datetime
    end_time: Optional[datetime]
    duration_seconds: Optional[int]
    error_message: Optional[str] = None


class IngestStatusResponse(BaseModel):
    latest_run: Optional[IngestRunResponse] = None
    endpoint_details: List[IngestRunDetailResponse] = []


class LogEntryResponse(BaseModel):
    run_id: Optional[str] = None
    source_system: str
    endpoint: str
    status: str
    rows_fetched: int
    rows_inserted: int
    error_message: Optional[str] = None
    timestamp: datetime


class DataQualityIssueResponse(BaseModel):
    issue_id: int
    issue_type: str
    severity: Severity
    table_name: str
    record_id: Optional[str] = None
    column_name: Optional[str] = None
    issue_description: str
    detected_at: datetime
    resolved_at: Optional[datetime] = None
    resolution_notes: Optional[str] = None


class CustomerResponse(BaseModel):
    customer_id: int
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    date_of_birth: Optional[str] = None
    gender: Optional[str] = None
    username: Optional[str] = None
    website: Optional[str] = None
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    image_url: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    source_system: str
    source_record_id: str


class ProductResponse(BaseModel):
    product_id: int
    title: str
    description: Optional[str] = None
    price: float
    category: Optional[str] = None
    brand: Optional[str] = None
    image_url: Optional[str] = None
    rating: Optional[float] = None
    stock: Optional[int] = None
    sku: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    source_system: str
    source_record_id: str


class OrderResponse(BaseModel):
    order_id: int
    customer_id: Optional[int] = None
    order_date: datetime
    total_amount: float
    status: Optional[str] = None
    shipping_address_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime
    source_system: str
    source_record_id: str


class SQLTaskResponse(BaseModel):
    task_id: str
    level: int
    title: str
    description: str
    scenario: str
    required_columns: List[str]
    constraints: List[str]
    hint: Optional[str] = None
    expected_row_count: Optional[int] = None
    sample_data_available: bool = True


class SQLExecutionRequest(BaseModel):
    query: str
    task_id: Optional[str] = None


class SQLExecutionResponse(BaseModel):
    success: bool
    rows_returned: int
    columns: List[str]
    data: List[Dict[str, Any]]
    execution_time_ms: float
    error_message: Optional[str] = None
    warnings: List[str] = []


class SchemaTableResponse(BaseModel):
    table_name: str
    schema_name: str
    columns: List[Dict[str, Any]]


class HealthResponse(BaseModel):
    status: str
    database_connected: bool
    timestamp: datetime


class IngestTriggerRequest(BaseModel):
    sources: Optional[List[str]] = None  # If None, ingest all
    force_refresh: bool = False

