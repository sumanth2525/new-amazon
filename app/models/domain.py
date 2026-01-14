"""Domain models for internal use"""
from dataclasses import dataclass
from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum


class SourceSystem(str, Enum):
    DUMMY_JSON = "DummyJSON"
    FAKE_STORE = "FakeStore"
    RANDOM_USER = "RandomUser"
    JSON_PLACEHOLDER = "JSONPlaceholder"
    REQRES = "ReqRes"
    FAKER_API = "FakerAPI"


@dataclass
class IngestRun:
    run_id: str
    run_start_time: datetime
    run_end_time: Optional[datetime] = None
    status: str = "running"
    total_endpoints: int = 0
    successful_endpoints: int = 0
    failed_endpoints: int = 0
    total_rows_fetched: int = 0
    total_rows_inserted: int = 0
    error_message: Optional[str] = None


@dataclass
class IngestRunDetail:
    run_id: str
    source_system: str
    endpoint: str
    status: str
    rows_fetched: int = 0
    rows_inserted: int = 0
    rows_updated: int = 0
    rows_rejected: int = 0
    start_time: datetime = None
    end_time: Optional[datetime] = None
    error_message: Optional[str] = None


@dataclass
class APIEndpoint:
    source_system: SourceSystem
    endpoint_url: str
    method: str = "GET"
    supports_pagination: bool = False
    pagination_type: Optional[str] = None  # 'page', 'skip', 'cursor'
    max_per_page: Optional[int] = None


@dataclass
class Watermark:
    source_system: str
    endpoint: str
    last_page: Optional[int] = None
    last_skip: Optional[int] = None
    last_cursor: Optional[str] = None
    last_fetched_at: Optional[datetime] = None
    total_fetched: int = 0

