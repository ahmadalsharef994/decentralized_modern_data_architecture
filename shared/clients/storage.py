import requests
import json
from typing import Dict, Any, List, Optional
import os
from ..utils.common import get_service_url, setup_logger

logger = setup_logger(__name__)

class StorageClient:
    """
    Client for interacting with the Storage Service
    """
    def __init__(self, base_url: Optional[str] = None):
        self.base_url = base_url or get_service_url("storage")
        self.api_prefix = "/api/v1"
        
    def store_data(self, data: Dict[str, Any], schema: str, partition: Optional[str] = None) -> Dict[str, Any]:
        """
        Store data in the appropriate destination based on schema
        """
        url = f"{self.base_url}{self.api_prefix}/data"
        payload = {
            "data": data,
            "schema": schema
        }
        
        if partition:
            payload["partition"] = partition
            
        logger.info(f"Storing data with schema {schema}")
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        return response.json()
    
    def get_data(self, data_id: str) -> Dict[str, Any]:
        """
        Retrieve specific data by ID
        """
        url = f"{self.base_url}{self.api_prefix}/data/{data_id}"
        
        logger.info(f"Getting data with ID {data_id}")
        response = requests.get(url)
        response.raise_for_status()
        
        return response.json()
    
    def search_data(self, query: Dict[str, Any], schema: Optional[str] = None, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """
        Search for data across storage solutions
        """
        url = f"{self.base_url}{self.api_prefix}/data/search"
        params = {
            "limit": limit,
            "offset": offset
        }
        
        if schema:
            params["schema"] = schema
            
        logger.info(f"Searching data with query {query}")
        response = requests.post(url, json=query, params=params)
        response.raise_for_status()
        
        return response.json()["results"]
        
    def get_schemas(self) -> List[Dict[str, Any]]:
        """
        List available data schemas
        """
        url = f"{self.base_url}{self.api_prefix}/schemas"
        
        logger.info("Getting available schemas")
        response = requests.get(url)
        response.raise_for_status()
        
        return response.json()
