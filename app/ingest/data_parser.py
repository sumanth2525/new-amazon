"""Parse API responses and extract structured data"""
import json
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
from app.models.domain import SourceSystem

logger = logging.getLogger(__name__)


class DataParser:
    """Parse API responses into structured data"""
    
    @staticmethod
    def parse_dummy_user(data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse DummyJSON user"""
        address = data.get("address", {})
        return {
            "email": data.get("email", "no_email"),
            "first_name": data.get("firstName"),
            "last_name": data.get("lastName"),
            "phone": data.get("phone"),
            "date_of_birth": data.get("birthDate"),
            "gender": data.get("gender"),
            "username": data.get("username"),
            "website": None,
            "company_name": data.get("company", {}).get("name") if data.get("company") else None,
            "job_title": data.get("company", {}).get("title") if data.get("company") else None,
            "image_url": data.get("image"),
            "address": {
                "street": address.get("address"),
                "city": address.get("city"),
                "state": address.get("state"),
                "postal_code": address.get("postalCode"),
                "country": None,
                "latitude": None,
                "longitude": None
            }
        }
    
    @staticmethod
    def parse_fake_user(data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse FakeStore user"""
        address = data.get("address", {})
        geolocation = address.get("geolocation", {})
        return {
            "email": data.get("email", "no_email"),
            "first_name": data.get("name", {}).get("firstname") if isinstance(data.get("name"), dict) else None,
            "last_name": data.get("name", {}).get("lastname") if isinstance(data.get("name"), dict) else None,
            "phone": data.get("phone"),
            "date_of_birth": None,
            "gender": None,
            "username": data.get("username"),
            "website": None,
            "company_name": None,
            "job_title": None,
            "image_url": None,
            "address": {
                "street": f"{address.get('number', '')} {address.get('street', '')}".strip(),
                "city": address.get("city"),
                "state": None,
                "postal_code": address.get("zipcode"),
                "country": None,
                "latitude": float(geolocation.get("lat")) if geolocation.get("lat") else None,
                "longitude": float(geolocation.get("long")) if geolocation.get("long") else None
            }
        }
    
    @staticmethod
    def parse_random_user(data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse RandomUser user"""
        name = data.get("name", {})
        location = data.get("location", {})
        return {
            "email": data.get("email", "no_email"),
            "first_name": name.get("first"),
            "last_name": name.get("last"),
            "phone": data.get("phone"),
            "date_of_birth": data.get("dob", {}).get("date")[:10] if data.get("dob", {}).get("date") else None,
            "gender": data.get("gender"),
            "username": data.get("login", {}).get("username"),
            "website": None,
            "company_name": None,
            "job_title": None,
            "image_url": data.get("picture", {}).get("large"),
            "address": {
                "street": f"{location.get('street', {}).get('number', '')} {location.get('street', {}).get('name', '')}".strip(),
                "city": location.get("city"),
                "state": location.get("state"),
                "postal_code": location.get("postcode"),
                "country": location.get("country"),
                "latitude": float(location.get("coordinates", {}).get("latitude")) if location.get("coordinates", {}).get("latitude") else None,
                "longitude": float(location.get("coordinates", {}).get("longitude")) if location.get("coordinates", {}).get("longitude") else None
            }
        }
    
    @staticmethod
    def parse_jph_user(data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse JSONPlaceholder user"""
        address = data.get("address", {})
        geo = address.get("geo", {})
        company = data.get("company", {})
        return {
            "email": data.get("email", "no_email"),
            "first_name": None,
            "last_name": None,
            "phone": None,
            "date_of_birth": None,
            "gender": None,
            "username": data.get("username"),
            "website": data.get("website"),
            "company_name": company.get("name"),
            "job_title": None,
            "image_url": None,
            "address": {
                "street": address.get("street"),
                "city": address.get("city"),
                "state": None,
                "postal_code": address.get("zipcode"),
                "country": None,
                "latitude": float(geo.get("lat")) if geo.get("lat") else None,
                "longitude": float(geo.get("lng")) if geo.get("lng") else None
            }
        }
    
    @staticmethod
    def parse_reqres_user(data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse ReqRes user"""
        return {
            "email": data.get("email", "no_email"),
            "first_name": data.get("first_name"),
            "last_name": data.get("last_name"),
            "phone": None,
            "date_of_birth": None,
            "gender": None,
            "username": None,
            "website": None,
            "company_name": None,
            "job_title": None,
            "image_url": data.get("avatar"),
            "address": None
        }
    
    @staticmethod
    def parse_faker_person(data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse FakerAPI person"""
        return {
            "email": data.get("email", "no_email"),
            "first_name": data.get("firstname"),
            "last_name": data.get("lastname"),
            "phone": data.get("phone"),
            "date_of_birth": data.get("birthday"),
            "gender": None,
            "username": None,
            "website": data.get("website", [{}])[0].get("url") if data.get("website") else None,
            "company_name": None,
            "job_title": None,
            "image_url": None,
            "address": {
                "street": data.get("address", {}).get("street"),
                "city": data.get("address", {}).get("city"),
                "state": data.get("address", {}).get("county"),
                "postal_code": data.get("address", {}).get("zipCode"),
                "country": data.get("address", {}).get("country"),
                "latitude": float(data.get("address", {}).get("latitude")) if data.get("address", {}).get("latitude") else None,
                "longitude": float(data.get("address", {}).get("longitude")) if data.get("address", {}).get("longitude") else None
            }
        }
    
    @classmethod
    def parse_user(cls, source: SourceSystem, data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse user based on source system"""
        parsers = {
            SourceSystem.DUMMY_JSON: cls.parse_dummy_user,
            SourceSystem.FAKE_STORE: cls.parse_fake_user,
            SourceSystem.RANDOM_USER: cls.parse_random_user,
            SourceSystem.JSON_PLACEHOLDER: cls.parse_jph_user,
            SourceSystem.REQRES: cls.parse_reqres_user,
            SourceSystem.FAKER_API: cls.parse_faker_person,
        }
        parser = parsers.get(source)
        if parser:
            return parser(data)
        return {}

