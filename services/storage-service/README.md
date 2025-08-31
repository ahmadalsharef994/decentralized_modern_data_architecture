# Storage Service

This service manages data persistence across data warehouse and data lake patterns.

## Features

- Multi-destination storage (S3, PostgreSQL, OpenSearch)
- Schema validation and versioning
- Data partitioning and indexing
- Access control and permissions
- Data lifecycle management

## Technology Stack

- Python 3.11
- FastAPI
- PostgreSQL
- OpenSearch
- AWS S3 SDK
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

3. API is available at `http://localhost:8002`

## API Endpoints

- `POST /data` - Store data in the appropriate destination
- `GET /data/{id}` - Retrieve specific data
- `GET /data/search` - Search for data across storage solutions
- `GET /schemas` - List available data schemas

## Architecture

The service follows a clean architecture approach:
- `app/api` - API endpoints
- `app/core` - Core storage logic
- `app/models` - Data models
- `app/adapters` - Storage-specific adapters
- `app/services` - External service integrations

## How it works

- Receives data plus schema, routes to the correct backend (OpenSearch, S3, Postgres) per schema policy.
- Maintains metadata for retrieval and audit. Provides search across stored data (mocked here).

## Data flow

1) Transformation posts standardized data with schema
2) Storage writes to primary backend and optionally secondary (e.g., S3 backup)
3) Emits index events for Search Service

## Triggers

- API calls from Transformation/Workflow
- Event-driven indexing to Search Service

## Deployment

- Local: FastAPI mock endpoints (8003)
- AWS: RDS for relational, S3 for lake, OpenSearch for search; ECS tasks with autoscaling

## Why this design

- Clear separation of storage concerns per data class
- Enables warehouse and lake patterns simultaneously
