# Service Interaction Diagram

```
┌─────────────────────┐     ┌─────────────────────┐     ┌─────────────────────┐
│                     │     │                     │     │                     │
│  Configuration      │     │      Extraction     │     │   Transformation    │
│     Service         │◄────┤       Service       │────►│      Service        │
│    (Stateless)      │     │      (Stateful)     │     │     (Stateless)     │
│                     │     │                     │     │                     │
└─────────────────────┘     └──────────┬──────────┘     └──────────┬──────────┘
                                      │                            │
                                      │                            │
                                      │                            │
                            ┌─────────▼──────────┐      ┌──────────▼──────────┐
                            │                    │      │                     │
                            │      Storage       │◄─────┤       Search        │
                            │      Service       │─────►│       Service       │
                            │     (Stateful)     │      │      (Stateful)     │
                            │                    │      │                     │
                            └─────────┬──────────┘      └─────────────────────┘
                                      │                            ▲
                                      │                            │
                                      │                            │
                            ┌─────────▼──────────┐                 │
                            │                    │                 │
                            │     Workflow       │─────────────────┘
                            │      Service       │
                            │     (Stateful)     │
                            │                    │
                            └────────────────────┘
```

## Service Communication Flow

1. **Configuration Service** (Stateless)
   - Provides configuration to Extraction Service
   - No persistent state between requests
   - Can be scaled horizontally

2. **Extraction Service** (Stateful)
   - Gets configurations from Configuration Service
   - Maintains state of extraction jobs
   - Notifies Transformation Service when extraction completes
   - Persists job state for recovery

3. **Transformation Service** (Stateless)
   - Processes data from Extraction Service
   - Sends transformed data to Storage Service
   - Does not maintain state between requests
   - Can be scaled horizontally for compute-intensive tasks

4. **Storage Service** (Stateful)
   - Stores data from Transformation Service
   - Notifies Search Service to index new data
   - Provides data to Workflow Service for tracking
   - Maintains persistent data state

5. **Search Service** (Stateful)
   - Indexes data from Storage Service
   - Maintains vector and text search indices
   - Handles semantic search queries
   - Tracks search history and analytics

6. **Workflow Service** (Stateful)
   - Orchestrates end-to-end data processing flows
   - Coordinates between all other services
   - Manages workflow state for failure recovery
   - Provides status monitoring and reporting

## State Management Approaches

### Stateless Services

- **Configuration Service**: Configurations stored in files/S3, no session state
- **Transformation Service**: Data processed in-memory, no persistence between requests

### Stateful Services

- **Extraction Service**: Job state stored in database
- **Storage Service**: Data stored in S3, RDS, and OpenSearch
- **Workflow Service**: Workflow state stored in database with Airflow
- **Search Service**: Indices stored in vector database/OpenSearch

## Scaling Characteristics

- **Horizontally Scalable**: Configuration Service, Transformation Service
- **Vertically Scalable**: Search Service (for memory-intensive operations)
- **Mixed Scaling**: Extraction Service, Storage Service, Workflow Service
