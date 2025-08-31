# Search Service

This service provides semantic search capabilities across the data extraction system.

## Features

- Natural language queries for data
- Vector-based semantic search
- Multi-schema search capability
- Query autocompletion and suggestions
- Result ranking and relevancy scoring
- Search analytics and logging

## Technology Stack

- Python 3.11
- FastAPI (for API)
- FAISS or Pinecone for vector search
- OpenSearch for full-text search
- Sentence Transformers for text embeddings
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

3. API is available at `http://localhost:8005`

## API Endpoints

- `POST /search` - Perform semantic search
- `GET /search/history` - Get search history
- `GET /search/suggestions` - Get query suggestions
- `GET /search/schemas` - List searchable schemas

## Architecture

The service follows a clean architecture approach:
- `app/api` - API endpoints
- `app/core` - Core search logic
- `app/models` - Data models
- `app/services` - External service integrations

## Stateful Components

This service maintains:
- Search indices (vector embeddings)
- Search history
- Query statistics

## How it works

- Ingests documents from Storage Service and builds text + vector indices.
- Exposes a `/search` endpoint that combines semantic (vector) and filter-based ranking.

## Data flow

1) Storage notifies Search to index new/updated data
2) Search fetches data, computes embeddings, updates index
3) Clients query `/search` with query + filters for ranked results

## Triggers

- API calls from Storage/Workflow to index documents
- Periodic reindex jobs (cron/Airflow)

## Deployment

- Local: FastAPI mock (8005), in-memory index
- AWS: OpenSearch + KNN or managed vector DB; ECS for API; batch indexing via ECS/Lambda

## Why this design

- Semantic search improves discovery and recall over keyword-only search
- Decoupled indexing enables elastic scaling and backfills

## Integration

The Search Service integrates with:
- Storage Service: To index and retrieve data
- Configuration Service: For schema definitions
