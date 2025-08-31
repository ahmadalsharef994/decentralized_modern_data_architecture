# Decentralized Data Extraction System

This project implements a modern, decentralized approach to data extraction, transformation, and storage. Built with microservices architecture, it utilizes Apache Spark, FastAPI, and is deployed on AWS infrastructure using Terraform.

## Architecture Overview

The system consists of the following microservices:

### Stateless Services
1. **Configuration Service** - Manages extraction configurations and settings (stateless)
2. **Transformation Service** - Handles data normalization and enrichment using Apache Spark (stateless)

### Stateful Services
3. **Extraction Service** - Responsible for data collection from various sources (stateful - maintains job state)
4. **Storage Service** - Manages persistence across data warehouse and data lake patterns (stateful - maintains data)
5. **Workflow Service** - Coordinates job scheduling and process flows using Apache Airflow (stateful - maintains workflow state)
6. **Search Service** - Provides semantic search capabilities across extracted data (stateful - maintains indices)

## Infrastructure

- AWS ECS with EC2 for container orchestration
- AWS Lambda for event-driven functions
- S3 for configuration storage and data lake implementation
- Amazon OpenSearch Service for search capabilities
- Amazon RDS PostgreSQL for relational data needs
- AWS Glue for ETL jobs
- AWS EventBridge for service communication

## How it works (end-to-end)

1) A workflow is created (extract → transform → store). The Workflow Service kicks off the process.
2) The Extraction Service reads the YAML config and pulls data from the source; raw data is saved (S3 in prod, mocked now).
3) The Transformation Service processes raw data into canonical schemas.
4) The Storage Service routes data to the right backend (OpenSearch/S3/Postgres) and emits indexing events.
5) The Search Service indexes documents for semantic and filtered search.
6) Status is tracked by the Workflow Service for observability and retries.

See `docs/service-interactions.md` and `docs/running-mock-implementation.md`.

## Triggers

- API-first: start jobs and workflows via REST
- Scheduled: cron via Airflow/MWAA
- Event-driven: EventBridge (e.g., on extraction complete)

## Deployment

- Local: docker-compose brings up all services with health checks
- AWS: Terraform provisions VPC, ECS, RDS, OpenSearch, S3, EventBridge; containers deployed to ECS on EC2

## Why these choices

- REST + FastAPI: widely adopted, fast to develop, strong typing
- YAML configs: human-readable, comment-friendly, standard in 2025
- Terraform: most widely used multi-cloud IaC, simple module reuse
- ECS on EC2: cost control and predictable performance for long-running services
- OpenSearch + Postgres + S3: balanced trio for search, relational needs, and lake storage

## Getting Started

### Prerequisites

- Docker
- Python 3.11+
- AWS CLI
- Terraform

### Setup

1. Clone the repository
2. Set up AWS credentials
3. Run `terraform init` in the infrastructure directory
4. Deploy infrastructure with `terraform apply`
5. Build and deploy services following the README in each service directory

## Project Structure

```
.
├── services/
│   ├── extraction-service/     # Data collection service (stateful)
│   ├── transformation-service/ # Data processing with Spark (stateless)
│   ├── storage-service/        # Data persistence management (stateful)
│   ├── workflow-service/       # Orchestration with Airflow (stateful)
│   ├── configuration-service/  # Configuration management (stateless)
│   └── search-service/         # Semantic search capabilities (stateful)
├── infrastructure/             # Terraform IaC
├── shared/                     # Shared libraries and utilities
└── docs/                       # Documentation
```

## Development

Each service can be developed and deployed independently. See individual service READMEs for specific instructions.

## Contributing

Please follow the standard fork, branch, and pull request workflow.

## License

[MIT](LICENSE)


'''

What “stateless” vs “stateful” means here

Stateless: each request is independent; the service does not need its own durable DB to keep per-job/session state. It can scale horizontally without coordinating in-memory state. Any state is externalized (e.g., S3, Postgres, EventBridge, Airflow/Glue, Redis).
Stateful: the service owns durable state (jobs, data, indices) required for correctness, so it needs a DB/storage and careful scaling/HA.
'''