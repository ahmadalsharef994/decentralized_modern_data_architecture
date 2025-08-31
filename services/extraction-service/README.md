# Extraction Service

This service is responsible for collecting data from various sources including websites, APIs, and databases.

## Features

- Multi-source data extraction (web scraping, API consumption, database extraction)
- Configurable extraction strategies
- Rate limiting and retry mechanisms
- Event-based notification of completed extractions
- Fault tolerance and error handling

## Technology Stack

- Python 3.11
- Scrapy (for web scraping)
- FastAPI (for API)
- Pydantic (for data models)
- AWS SDK for Python (boto3)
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

3. API is available at `http://localhost:8000`

## API Endpoints

- `POST /extractions` - Start a new extraction job
- `GET /extractions/{job_id}` - Get status of an extraction job
- `GET /extractions` - List all extraction jobs
- `GET /sources` - List available data sources
- `POST /sources` - Add a new data source configuration

## Configuration

Extraction sources are configured via YAML files in the `configs` directory.

## Architecture

The service follows a clean architecture approach:
- `app/api` - API endpoints
- `app/core` - Core business logic
- `app/models` - Data models
- `app/extractors` - Source-specific extraction logic
- `app/services` - External service integrations

## How it works

- Stateless control plane, stateful job tracking. Jobs are created via `POST /extractions`, queued, and processed asynchronously with background tasks (or workers in production).
- Configs are fetched from the Configuration Service (YAML-first). Extractors (e.g., `bayut`) read selectors and parameters from config to produce raw records.
- On completion, a notification/event is emitted (EventBridge in AWS) and a result location (S3 path or API URL) is attached to the job.

## Data flow

1) Request → `POST /extractions` with `config_name` and parameters
2) Fetch config → Configuration Service (YAML)
3) Extract → website/API/database using source-specific extractor
4) Output → raw JSON to S3 (mocked) and job updated with `result_location`
5) Notify → Workflow/Transformation Services via event or API call (mocked)

## Triggers

- Manual via API
- Scheduled via Workflow Service (cron/Airflow)
- Event-driven via EventBridge (on new config/version or upstream signal)

## Deployment

- Local: via docker-compose (port 8000)
- AWS: containerized on ECS (EC2), autoscaled on CPU/queue depth; S3 for outputs; EventBridge for notifications

## Why this design

- Separation of concerns: extraction stays focused on source access, rate-limits, resilience
- YAML configs make adding a new source a config change, not a code change
- Async processing supports slow sources and resiliency with retries/backoff

## State and scaling

- Stateful: tracks job states; persist to DB in production (RDS/Postgres)
- Scale out workers for concurrency; isolate site-specific limits; circuit-break on failures
