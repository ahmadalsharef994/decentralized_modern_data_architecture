# Configuration Service

This service manages extraction configurations and settings for all services.

## Features

- Centralized configuration management
- Version control for configurations
- Configuration validation
- Dynamic configuration updates
- Secure parameter storage

## Technology Stack

- Python 3.11
- FastAPI
- AWS Parameter Store
- YAML/JSON processing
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

3. API is available at `http://localhost:8004`

## API Endpoints

- `GET /configs` - List all available configurations
- `GET /configs/{name}` - Get specific configuration
- `POST /configs` - Create new configuration
- `PUT /configs/{name}` - Update configuration
- `GET /configs/{name}/validate` - Validate configuration syntax

## Architecture

- `app/api` - API endpoints
- `app/core` - Core configuration logic
- `app/models` - Data models
- `app/validators` - Configuration validators
- `app/services` - External service integrations

## How it works

- Acts as the source of truth for extraction/transformation schemas and selectors.
- Stores YAML configs per source. Services request configs at runtime and cache them briefly.
- Supports versioning (v1, v2…) to safely roll out changes.

## Data flow

1) Client or Workflow requests a config by name
2) Service loads YAML (local/S3/Parameter Store), validates against schema
3) Returns config to caller with version and ETag for caching

## Triggers

- Manual updates via API/PRs
- GitOps: S3/ObjectCreated events to invalidate cache

## Deployment

- Local via docker-compose (8004)
- AWS: ECS service, S3 for configs, optional SSM Parameter Store for secrets

## Why this design

- Decouples configuration from code → new sources via config only
- YAML is readable, supports comments, widely used in 2025
