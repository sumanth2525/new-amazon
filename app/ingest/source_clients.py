"""API client implementations for each data source"""
import httpx
import logging
import json
import asyncio
from typing import Dict, Any, List, Optional
from datetime import datetime
from app.models.domain import SourceSystem, APIEndpoint, Watermark
from app.config import settings

logger = logging.getLogger(__name__)


class BaseAPIClient:
    """Base class for API clients"""
    
    def __init__(self, source_system: SourceSystem, base_url: str):
        self.source_system = source_system
        self.base_url = base_url
        self.timeout = settings.API_TIMEOUT_SECONDS
        self.max_retries = settings.MAX_RETRIES
        self.backoff_factor = settings.RETRY_BACKOFF_FACTOR
    
    async def fetch(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """Fetch data from API with retries"""
        url = f"{self.base_url}{endpoint}"
        
        for attempt in range(self.max_retries):
            try:
                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    response = await client.get(url, params=params)
                    response.raise_for_status()
                    return response.json()
            except httpx.HTTPError as e:
                if attempt == self.max_retries - 1:
                    logger.error(f"Failed to fetch {url} after {self.max_retries} attempts: {e}")
                    raise
                wait_time = self.backoff_factor ** attempt
                logger.warning(f"Retry {attempt + 1}/{self.max_retries} for {url} after {wait_time}s")
                await asyncio.sleep(wait_time)
        
        raise Exception(f"Failed to fetch {url}")


class DummyJSONClient(BaseAPIClient):
    """Client for DummyJSON API"""
    
    def __init__(self):
        super().__init__(SourceSystem.DUMMY_JSON, "https://dummyjson.com")
    
    async def fetch_users(self, skip: int = 0, limit: int = 30) -> Dict[str, Any]:
        """Fetch users with pagination"""
        return await self.fetch("/users", params={"skip": skip, "limit": limit})
    
    async def fetch_products(self, skip: int = 0, limit: int = 30) -> Dict[str, Any]:
        """Fetch products with pagination"""
        return await self.fetch("/products", params={"skip": skip, "limit": limit})
    
    async def fetch_carts(self, skip: int = 0, limit: int = 30) -> Dict[str, Any]:
        """Fetch carts with pagination"""
        return await self.fetch("/carts", params={"skip": skip, "limit": limit})


class FakeStoreClient(BaseAPIClient):
    """Client for Fake Store API"""
    
    def __init__(self):
        super().__init__(SourceSystem.FAKE_STORE, "https://fakestoreapi.com")
    
    async def fetch_users(self) -> List[Dict[str, Any]]:
        """Fetch all users"""
        return await self.fetch("/users")
    
    async def fetch_products(self) -> List[Dict[str, Any]]:
        """Fetch all products"""
        return await self.fetch("/products")
    
    async def fetch_orders(self) -> List[Dict[str, Any]]:
        """Fetch all orders"""
        return await self.fetch("/orders")


class RandomUserClient(BaseAPIClient):
    """Client for Random User API"""
    
    def __init__(self):
        super().__init__(SourceSystem.RANDOM_USER, "https://randomuser.me/api")
    
    async def fetch_users(self, results: int = 100) -> Dict[str, Any]:
        """Fetch random users"""
        return await self.fetch("/", params={"results": results})


class JSONPlaceholderClient(BaseAPIClient):
    """Client for JSONPlaceholder API"""
    
    def __init__(self):
        super().__init__(SourceSystem.JSON_PLACEHOLDER, "https://jsonplaceholder.typicode.com")
    
    async def fetch_users(self) -> List[Dict[str, Any]]:
        """Fetch all users"""
        return await self.fetch("/users")
    
    async def fetch_posts(self) -> List[Dict[str, Any]]:
        """Fetch all posts"""
        return await self.fetch("/posts")
    
    async def fetch_comments(self) -> List[Dict[str, Any]]:
        """Fetch all comments"""
        return await self.fetch("/comments")


class ReqResClient(BaseAPIClient):
    """Client for ReqRes API"""
    
    def __init__(self):
        super().__init__(SourceSystem.REQRES, "https://reqres.in/api")
    
    async def fetch_users(self, page: int = 1) -> Dict[str, Any]:
        """Fetch users with pagination"""
        return await self.fetch("/users", params={"page": page})


class FakerAPIClient(BaseAPIClient):
    """Client for FakerAPI"""
    
    def __init__(self):
        super().__init__(SourceSystem.FAKER_API, "https://fakerapi.it/api/v1")
    
    async def fetch_persons(self, quantity: int = 100) -> Dict[str, Any]:
        """Fetch persons"""
        return await self.fetch("/persons", params={"_quantity": quantity})


# Client registry
CLIENTS = {
    SourceSystem.DUMMY_JSON: DummyJSONClient(),
    SourceSystem.FAKE_STORE: FakeStoreClient(),
    SourceSystem.RANDOM_USER: RandomUserClient(),
    SourceSystem.JSON_PLACEHOLDER: JSONPlaceholderClient(),
    SourceSystem.REQRES: ReqResClient(),
    SourceSystem.FAKER_API: FakerAPIClient(),
}

