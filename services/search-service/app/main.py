from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Dict, List, Any, Optional
from datetime import datetime
import numpy as np
import json
import uuid
import os

app = FastAPI(title="Search Service")

# In a production environment, we'd use a proper vector database like FAISS, Pinecone, or Elasticsearch
# For mock purposes, we'll use a simple in-memory dict to simulate vector search
class MockVectorIndex:
    def __init__(self):
        self.data = {}
        self.vectors = {}
        
    def add_document(self, doc_id, doc_data, vector):
        self.data[doc_id] = doc_data
        self.vectors[doc_id] = vector
    
    def search(self, query_vector, limit=10):
        # In real implementation, this would be a proper vector similarity search
        # For mock purposes, we'll return random results
        doc_ids = list(self.data.keys())
        if not doc_ids:
            return []
            
        # Return random subset of docs with fake scores
        import random
        result_count = min(limit, len(doc_ids))
        selected_ids = random.sample(doc_ids, result_count)
        
        results = []
        for i, doc_id in enumerate(selected_ids):
            # Generate fake score between 0.5 and 0.95
            score = 0.95 - (i * 0.05)
            results.append({
                "id": doc_id,
                "score": score,
                "document": self.data[doc_id]
            })
        
        return results

# Mock embedding function
def get_embedding(text):
    # In real implementation, this would use a model like sentence-transformers
    # For mock purposes, return random vector
    return np.random.rand(384).tolist()  # 384-dim random vector

# Initialize mock index
vector_index = MockVectorIndex()

# Mock data
mock_properties = [
    {
        "id": "prop-001",
        "listing_title": "Luxurious 2 BR Apartment with Marina View",
        "description": "Beautiful apartment with panoramic views of Dubai Marina. Modern finishes, high-end appliances, and floor-to-ceiling windows.",
        "price": {
            "value": 120000,
            "currency": "AED",
            "period": "yearly"
        },
        "location": {
            "neighborhood": "Dubai Marina",
            "city": "Dubai",
            "country": "UAE"
        },
        "bedrooms": 2,
        "bathrooms": 2,
        "size": 1200,
        "amenities": ["pool", "gym", "parking", "security"],
        "source": "bayut",
    },
    {
        "id": "prop-002",
        "listing_title": "Modern 1 BR in Downtown",
        "description": "Contemporary 1-bedroom apartment in the heart of Downtown Dubai. Walking distance to Dubai Mall and Burj Khalifa.",
        "price": {
            "value": 90000,
            "currency": "AED",
            "period": "yearly"
        },
        "location": {
            "neighborhood": "Downtown Dubai",
            "city": "Dubai",
            "country": "UAE"
        },
        "bedrooms": 1,
        "bathrooms": 1.5,
        "size": 850,
        "amenities": ["pool", "gym", "parking"],
        "source": "bayut",
    },
    {
        "id": "prop-003",
        "listing_title": "Spacious 3 BR Villa with Private Pool",
        "description": "Elegant villa with private pool, garden, and entertainment area. Perfect for families looking for privacy and luxury.",
        "price": {
            "value": 180000,
            "currency": "AED",
            "period": "yearly"
        },
        "location": {
            "neighborhood": "Palm Jumeirah",
            "city": "Dubai",
            "country": "UAE"
        },
        "bedrooms": 3,
        "bathrooms": 3.5,
        "size": 3200,
        "amenities": ["private pool", "garden", "parking", "security", "maid's room"],
        "source": "bayut",
    }
]

# Add mock data to index
for prop in mock_properties:
    # Create embedding from title and description
    text_for_embedding = f"{prop['listing_title']} {prop['description']}"
    vector = get_embedding(text_for_embedding)
    vector_index.add_document(prop['id'], prop, vector)

class SearchRequest(BaseModel):
    query: str
    filters: Optional[Dict[str, Any]] = None
    limit: Optional[int] = 10

class SearchHistoryItem(BaseModel):
    id: str
    query: str
    filters: Optional[Dict[str, Any]] = None
    result_count: int
    timestamp: datetime

# Mock search history
search_history = []

@app.post("/api/v1/search")
async def semantic_search(request: SearchRequest):
    """
    Perform semantic search across indexed data
    """
    query = request.query
    
    # Get query embedding
    query_vector = get_embedding(query)
    
    # Search vector index
    search_results = vector_index.search(query_vector, limit=request.limit)
    
    # Apply filters if provided (in real impl, this might be part of the vector search)
    if request.filters:
        filtered_results = []
        for result in search_results:
            doc = result["document"]
            match = True
            
            for key, value in request.filters.items():
                # Handle nested properties with dot notation (e.g. "location.city")
                if "." in key:
                    parts = key.split(".")
                    curr = doc
                    for part in parts[:-1]:
                        if isinstance(curr, dict) and part in curr:
                            curr = curr[part]
                        else:
                            match = False
                            break
                    if match and (parts[-1] not in curr or curr[parts[-1]] != value):
                        match = False
                # Handle direct property
                elif key not in doc or doc[key] != value:
                    match = False
            
            if match:
                filtered_results.append(result)
        search_results = filtered_results
    
    # Save search to history
    history_item = SearchHistoryItem(
        id=str(uuid.uuid4()),
        query=query,
        filters=request.filters,
        result_count=len(search_results),
        timestamp=datetime.now()
    )
    search_history.append(history_item.dict())
    
    return {
        "results": search_results,
        "total": len(search_results),
        "search_id": history_item.id
    }

@app.get("/api/v1/search/history")
async def get_search_history(limit: int = Query(10, ge=1, le=100)):
    """
    Get search history
    """
    return {
        "history": search_history[-limit:]
    }

@app.get("/api/v1/search/suggestions")
async def get_search_suggestions(prefix: str = Query(..., min_length=1)):
    """
    Get query suggestions based on prefix
    """
    # In real implementation, this would use search analytics and common queries
    # For mock purposes, return hardcoded suggestions
    suggestions = []
    
    if "apartment" in prefix.lower():
        suggestions.extend(["apartment in Dubai Marina", "apartment with balcony", "apartment near metro"])
    elif "villa" in prefix.lower():
        suggestions.extend(["villa with private pool", "villa in Palm Jumeirah", "villa with garden"])
    elif "dubai" in prefix.lower():
        suggestions.extend(["Dubai Marina apartments", "Dubai Downtown", "Dubai Hills Estate"])
    else:
        suggestions.extend(["apartments for rent", "villas for sale", "properties with pool"])
    
    # Filter by prefix
    filtered = [s for s in suggestions if s.lower().startswith(prefix.lower())]
    
    return {
        "suggestions": filtered
    }

@app.get("/api/v1/search/schemas")
async def get_search_schemas():
    """
    Get available schemas for search
    """
    # In real implementation, this would fetch from Configuration Service
    return {
        "schemas": [
            {
                "name": "property_listing",
                "fields": [
                    {"name": "listing_title", "type": "text", "searchable": True},
                    {"name": "description", "type": "text", "searchable": True},
                    {"name": "price.value", "type": "number", "filterable": True},
                    {"name": "location.city", "type": "keyword", "filterable": True},
                    {"name": "location.neighborhood", "type": "keyword", "filterable": True},
                    {"name": "bedrooms", "type": "number", "filterable": True},
                    {"name": "bathrooms", "type": "number", "filterable": True},
                    {"name": "size", "type": "number", "filterable": True},
                    {"name": "amenities", "type": "keyword", "filterable": True},
                ]
            }
        ]
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "search"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
