# Workflow Service

This service coordinates job scheduling and process flows using Apache Airflow.

## Features

- Workflow definition and orchestration
- Job scheduling (periodic, event-triggered)
- Dependency management between services
- Error handling and retries
- Monitoring and reporting
- Integration with Search Service for indexing
- State persistence for workflow recovery

## Technology Stack

- Python 3.11
- Apache Airflow
- FastAPI (for API)
- AWS EventBridge
- Docker

## How it works

- Provides APIs to start workflows (e.g., extract → transform → store) and monitors their progress.
- For mocks, executes steps sequentially in background tasks; in prod, delegates to Airflow DAGs or EventBridge rules driving ECS/Lambda.

## Data flow

1) Client calls `POST /workflows` with `workflow_type` and `config_name`
2) Workflow triggers Extraction → awaits completion → triggers Transformation → awaits completion → triggers Storage
3) Optionally triggers Search indexing and returns summary

## Triggers

- Manual API call
- Cron schedules (Airflow DAGs)
- Event-driven on upstream events (EventBridge)

## Deployment

- Local: FastAPI mock (8004)
- AWS: Airflow for orchestration (MWAA) with ECS tasks/Lambdas; EventBridge for events; state persisted in RDS

## Why this design

- Central place to declare and observe workflows
- Swappable execution backends (background tasks locally, Airflow/EventBridge in cloud)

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

3. API is available at `http://localhost:8003`
4. Airflow UI is available at `http://localhost:8080`

## API Endpoints

- `POST /workflows` - Create a new workflow
- `GET /workflows/{id}` - Get workflow details
- `POST /workflows/{id}/trigger` - Manually trigger workflow
- `GET /jobs` - List all jobs
- `GET /jobs/{id}` - Get job details

## Architecture

- `app/api` - API endpoints
- `app/core` - Core workflow logic
- `app/models` - Data models
- `app/dags` - Airflow DAG definitions
- `app/operators` - Custom Airflow operators
