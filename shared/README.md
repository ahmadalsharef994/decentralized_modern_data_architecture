# Shared Libraries

This directory contains shared code, models, and utilities used across multiple services in the project.

## Contents

- `models/` - Shared data models and schemas
- `utils/` - Common utility functions
- `clients/` - Client libraries for service-to-service communication
- `middleware/` - Shared API middleware
- `config/` - Common configuration utilities

## Usage

### Installation

Each service should include the shared libraries as a dependency:

```bash
pip install -e ../shared
```

Or in requirements.txt:

```
-e ../shared
```

### Importing

```python
# Import shared models
from shared.models.property import Property

# Import shared utilities
from shared.utils.logging import setup_logger

# Import shared clients
from shared.clients.storage import StorageClient
```
