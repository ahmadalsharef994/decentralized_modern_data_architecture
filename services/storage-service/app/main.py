from fastapi import FastAPI, HTTPException, Body
from typing import Dict, List, Any, Optional
from pydantic import BaseModel
from datetime import datetime
import uuid
import json
import os

app = FastAPI(title="Storage Service")

# In a real implementation, this would use:
# - Amazon S3 for raw data/data lake
# - PostgreSQL/RDS for relational data
# - OpenSearch for searchable data
# Here we use a simple in-memory store for demonstration

# Mock storage backends
class MockStorage:
    def __init__(self, storage_type):
        self.storage_type = storage_type
        self.data = {}
        
    def store(self, data_id, data, metadata=None):
        self.data[data_id] = {
            "content": data,
            "metadata": metadata or {},
            "stored_at": datetime.now().isoformat()
        }
        return data_id
        
    def retrieve(self, data_id):
        if data_id not in self.data:
            return None
        return self.data[data_id]
        
    def search(self, query):
        # Very basic mock search
        results = []
        for data_id, item in self.data.items():
            if query.lower() in json.dumps(item["content"]).lower():
                results.append({"id": data_id, "data": item})
        return results

# Initialize mock storage backends
s3_storage = MockStorage("s3")
postgres_storage = MockStorage("postgres")
opensearch_storage = MockStorage("opensearch")

# Schema to storage mapping
schema_storage_map = {
    "property_listing": {
        "primary": opensearch_storage,
        "secondary": s3_storage
    },
    "raw_extraction": {
        "primary": s3_storage
    },
    "transformed_data": {
        "primary": postgres_storage,
        "secondary": s3_storage
    }
}

class StorageRequest(BaseModel):
    data: Any
    schema: str
    partition: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

@app.post("/api/v1/data")
async def store_data(request: StorageRequest):
    """Store data in the appropriate storage backend based on schema"""
    if request.schema not in schema_storage_map:
        raise HTTPException(status_code=400, detail=f"Unknown schema: {request.schema}")
        
    # Generate a unique ID for this data
    data_id = str(uuid.uuid4())
    
    # Store in primary storage
    primary_storage = schema_storage_map[request.schema]["primary"]
    primary_storage.store(data_id, request.data, {
        "schema": request.schema,
        "partition": request.partition,
        "metadata": request.metadata
    })
    
    # If there's a secondary storage, store there too
    if "secondary" in schema_storage_map[request.schema]:
        secondary_storage = schema_storage_map[request.schema]["secondary"]
        secondary_storage.store(data_id, request.data, {
            "schema": request.schema,
            "partition": request.partition,
            "metadata": request.metadata
        })
    
    # In a real implementation, we'd send a notification to the Search Service to index
    # For demo, just print that we would do this
    if primary_storage.storage_type == "opensearch":
        print(f"Notifying search service to index data_id: {data_id}")
        # search_service_url = "http://search-service:8005/api/v1/index"
        # requests.post(search_service_url, json={"data_id": data_id, "data": request.data})
    
    return {
        "data_id": data_id,
        "schema": request.schema,
        "storage_type": primary_storage.storage_type,
        "status": "success"
    }

@app.get("/api/v1/data/{data_id}")
async def get_data(data_id: str):
    """Retrieve data by ID"""
    # Try each storage backend
    for schema, storages in schema_storage_map.items():
        primary_result = storages["primary"].retrieve(data_id)
        if primary_result:
            return {
                "data_id": data_id,
                "data": primary_result["content"],
                "metadata": primary_result["metadata"],
                "stored_at": primary_result["stored_at"]
            }
            
    raise HTTPException(status_code=404, detail=f"Data with ID {data_id} not found")

@app.post("/api/v1/data/search")
async def search_data(
    query: str = Body(..., embed=True), 
    schema: Optional[str] = Body(None, embed=True)
):
    """Search for data across storage backends"""
    results = []
    
    # If schema specified, only search in that schema's storage
    if schema:
        if schema not in schema_storage_map:
            raise HTTPException(status_code=400, detail=f"Unknown schema: {schema}")
            
        primary_storage = schema_storage_map[schema]["primary"]
        results = primary_storage.search(query)
    else:
        # Search across all storage backends
        for schema, storages in schema_storage_map.items():
            schema_results = storages["primary"].search(query)
            for result in schema_results:
                result["schema"] = schema
            results.extend(schema_results)
    
    return {
        "query": query,
        "results": results,
        "count": len(results)
    }

@app.get("/api/v1/schemas")
async def list_schemas():
    """List available schemas"""
    schema_details = {}
    
    for schema, storages in schema_storage_map.items():
        storage_types = [storages["primary"].storage_type]
        if "secondary" in storages:
            storage_types.append(storages["secondary"].storage_type)
            
        schema_details[schema] = {
            "storage_types": storage_types,
            "item_count": len(storages["primary"].data)
        }
    
    return {
        "schemas": schema_details
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "storage"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
