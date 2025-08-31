from fastapi import APIRouter, HTTPException, BackgroundTasks, Depends
from typing import List, Optional
from uuid import UUID
from datetime import datetime
import time

from app.models.extraction import (
    ExtractionJob,
    ExtractionSource,
    ExtractionJobStatus,
)
from app.core.extraction_manager import ExtractionManager

router = APIRouter()
# Mock data for demo purposes
extraction_jobs = []

@router.post("/extractions", response_model=ExtractionJob)
async def create_extraction_job(job: ExtractionJob, background_tasks: BackgroundTasks):
    """
    Create a new extraction job and queue it for processing
    """
    job_id = len(extraction_jobs) + 1
    
    new_job = ExtractionJob(
        id=job_id,
        source_id=job.source_id,
        parameters=job.parameters or {},
        status=ExtractionJobStatus.QUEUED,
        created_at=datetime.now(),
        updated_at=datetime.now(),
        completed_at=None,
        result_location=None,
    )
    
    # Add to mock storage
    extraction_jobs.append(new_job)
    
    # Background task to simulate processing
    background_tasks.add_task(process_extraction_job, job_id)
    
    return new_job

@router.get("/extractions", response_model=List[ExtractionJob])
async def list_extraction_jobs(
    status: Optional[ExtractionJobStatus] = None, 
    limit: int = 100, 
    offset: int = 0
):
    """
    List all extraction jobs, filtered by status if provided
    """
    if status:
        filtered_jobs = [job for job in extraction_jobs if job.status == status]
    else:
        filtered_jobs = extraction_jobs
    
    return filtered_jobs[offset:offset+limit]

@router.get("/extractions/{job_id}", response_model=ExtractionJob)
async def get_extraction_job(job_id: int):
    """
    Get status and details of a specific extraction job
    """
    for job in extraction_jobs:
        if job.id == job_id:
            return job
    
    raise HTTPException(status_code=404, detail=f"Extraction job {job_id} not found")

@router.get("/sources", response_model=List[ExtractionSource])
async def list_sources():
    """
    List all available data sources for extraction
    """
    # Mock data sources
    sources = [
        ExtractionSource(
            id="bayut",
            name="Bayut Real Estate",
            type="website",
            description="Extracts property listings from Bayut",
            parameters_schema={"type": "object", "properties": {"region": {"type": "string"}}}
        ),
        ExtractionSource(
            id="api-source",
            name="REST API Source",
            type="api",
            description="Extracts data from REST APIs",
            parameters_schema={"type": "object", "properties": {"url": {"type": "string"}}}
        )
    ]
    
    return sources

# Mock function to simulate job processing
def process_extraction_job(job_id: int):
    # Find the job
    for job in extraction_jobs:
        if job.id == job_id:
            # Update status to processing
            job.status = ExtractionJobStatus.PROCESSING
            job.updated_at = datetime.now()
            
            # Simulate processing time
            time.sleep(2)
            
            # Update to completed
            job.status = ExtractionJobStatus.COMPLETED
            job.updated_at = datetime.now()
            job.completed_at = datetime.now()
            job.result_location = f"s3://data-bucket/extractions/{job_id}/results.json"
            break
