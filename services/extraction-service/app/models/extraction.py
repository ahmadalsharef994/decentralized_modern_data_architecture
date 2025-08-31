from enum import Enum
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
from datetime import datetime

class ExtractionJobStatus(str, Enum):
    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class ExtractionSourceType(str, Enum):
    WEBSITE = "website"
    API = "api"
    DATABASE = "database"
    FILE = "file"

class ExtractionJob(BaseModel):
    # Unified model for both creation and responses in the PoC
    # For creation, client provides: source_id, parameters
    # Service fills the rest.
    id: Optional[int] = None
    source_id: str
    parameters: Dict[str, Any] = Field(default_factory=dict)
    status: Optional[ExtractionJobStatus] = ExtractionJobStatus.QUEUED
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    result_location: Optional[str] = None
    error: Optional[str] = None

class ExtractionSource(BaseModel):
    id: str
    name: str
    type: str
    description: str
    parameters_schema: Dict[str, Any]
