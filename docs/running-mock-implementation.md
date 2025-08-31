# Running the Decentralized Data Extraction System

This guide explains how to run the mock implementation of the decentralized data extraction system. For full production deployment, see the AWS deployment guide.

## Prerequisites

- Docker and Docker Compose
- Python 3.11+

## Quick Start

1. Clone the repository
2. Start all services with Docker Compose:

```bash
cd decentralized_modern
docker-compose up -d
```

3. Check that all services are running:

```bash
docker-compose ps
```

## Manual Service Startup

If you prefer to start services individually for development:

### 1. Configuration Service (Stateless)

```bash
cd services/configuration-service
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

### 2. Extraction Service (Stateful)

```bash
cd services/extraction-service
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 3. Transformation Service (Stateless)

```bash
cd services/transformation-service
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8002
```

### 4. Storage Service (Stateful)

```bash
cd services/storage-service
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8003
```

### 5. Workflow Service (Stateful)

```bash
cd services/workflow-service
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8004
```

### 6. Search Service (Stateful)

```bash
cd services/search-service
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8005
```

## Testing the System

### 1. Create a Workflow

```bash
curl -X POST http://localhost:8004/api/v1/workflows \
  -H "Content-Type: application/json" \
  -d '{"workflow_type": "extract_transform_store", "config_name": "bayut", "parameters": {"region": "dubai"}}'
```

This will start a complete workflow that:
1. Extracts data from Bayut (simulated)
2. Transforms the data
3. Stores the data
4. Indexes the data for search

### 2. Check Workflow Status

Use the workflow ID from the previous response:

```bash
curl http://localhost:8004/api/v1/workflows/{workflow_id}
```

### 3. Search for Data

Once the workflow is complete:

```bash
curl -X POST http://localhost:8005/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "apartment dubai marina", "limit": 10}'
```

## Service Health Checks

All services expose a health endpoint:

```bash
curl http://localhost:8000/health  # Extraction
curl http://localhost:8001/health  # Configuration
curl http://localhost:8002/health  # Transformation
curl http://localhost:8003/health  # Storage
curl http://localhost:8004/health  # Workflow
curl http://localhost:8005/health  # Search
```

## Monitoring Services

The docker-compose.yml file includes health checks that will automatically monitor service health. For more detailed monitoring in a production environment, consider setting up:

1. Prometheus for metrics
2. Grafana for visualization
3. ELK stack for logging

## Troubleshooting

### Service Dependencies

Services have the following dependencies:
- Extraction depends on Configuration
- Transformation depends on Extraction
- Storage is independent
- Search depends on Storage
- Workflow depends on all other services

If a service fails to start, ensure its dependencies are running.

### Common Issues

1. **Port conflicts**: Ensure no other services are using ports 8000-8005
2. **Database connections**: In a real implementation, check database connectivity
3. **Environment variables**: Ensure all required environment variables are set

For more detailed troubleshooting, check the logs:

```bash
docker-compose logs -f {service-name}
```
