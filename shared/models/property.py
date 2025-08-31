from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class PropertyType(str, Enum):
    APARTMENT = "apartment"
    VILLA = "villa"
    TOWNHOUSE = "townhouse"
    PENTHOUSE = "penthouse"
    OFFICE = "office"
    RETAIL = "retail"
    LAND = "land"
    OTHER = "other"

class PropertyPurpose(str, Enum):
    RENT = "rent"
    SALE = "sale"

class Agent(BaseModel):
    name: str
    phone: str
    email: Optional[str] = None
    company: str
    license_number: Optional[str] = None

class Location(BaseModel):
    country: str
    city: str
    area: str
    building: Optional[str] = None
    street: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None

class Property(BaseModel):
    id: str
    reference_id: Optional[str] = None
    title: str
    description: str
    type: PropertyType
    purpose: PropertyPurpose
    price: float
    currency: str = "AED"
    size: float  # in sqft
    size_unit: str = "sqft"
    bedrooms: Optional[int] = None
    bathrooms: Optional[int] = None
    features: List[str] = []
    amenities: List[str] = []
    images: List[str] = []
    location: Location
    agent: Agent
    created_at: datetime
    updated_at: datetime
    source_url: Optional[str] = None
    source: str  # e.g., "bayut"
    raw_data: Optional[Dict[str, Any]] = None
