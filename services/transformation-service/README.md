# Transformation Service

This service is responsible for processing and transforming extracted data using Apache Spark.

## Features

- Distributed data processing with Apache Spark
- Schema validation and enforcement
- Data enrichment from multiple sources
- Data quality checks and reporting
- Support for different output formats (JSON, Parquet, etc.)

## Technology Stack

- Python 3.11
- Apache Spark 3.5
- FastAPI
- Pydantic
- Docker

## Getting Started

### Local Development

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the service:
   ```bash
   uvicorn app.main:app --reload
   ```

3. API is available at `http://localhost:8001`

## API Endpoints

- `POST /transformations` - Start a new transformation job
- `GET /transformations/{job_id}` - Get status of a transformation job
- `GET /transformations` - List all transformation jobs
- `GET /schemas` - List available data schemas

## Architecture

The service follows a clean architecture approach:
- `app/api` - API endpoints
- `app/core` - Core transformation logic
- `app/models` - Data models
- `app/transformers` - Domain-specific transformers
- `app/services` - External service integrations

## How it works

- Receives a reference to raw data (e.g., S3 path or extraction result URL) and a target schema.
- Applies deterministic transforms (cleaning, parsing, enrichment) using DataFrame-like pipelines (Spark in prod; mocked here).
- Outputs standardized records and emits completion events.

## Data flow

1) Triggered by extraction completion or workflow step
2) Reads raw JSON/CSV (mocked) from the provided `data_location`
3) Transforms to canonical schemas (e.g., `property_listing`)
4) Posts results to Storage Service and returns a `results_location`

## Triggers

- API call from Workflow/Extraction
- EventBridge rule on Extraction Job Completed
- Scheduled backfills via Airflow cron

## Deployment

- Local: FastAPI mock endpoints (8002) without Spark
- AWS: Use AWS Glue or EMR on EKS for Spark jobs; API runs on ECS; jobs queued via EventBridge/SQS

## Why this design

- Stateless API with scalable compute jobs aligns with bursty workloads
- Spark/Glue are industry-standard for batch/large-scale processing in 2025
