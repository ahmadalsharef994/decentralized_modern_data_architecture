import logging
import os
import json
from typing import Optional, Dict, Any

def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """
    Set up a logger with the given name and level
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Create console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    
    # Create formatter
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    
    # Add handler to logger
    logger.addHandler(console_handler)
    
    return logger

def get_service_url(service_name: str) -> str:
    """
    Get the URL for a service based on environment variables or defaults
    """
    # Check for environment variables
    host = os.environ.get(f"{service_name.upper()}_SERVICE_HOST", service_name)
    port = os.environ.get(f"{service_name.upper()}_SERVICE_PORT", 
                         {"extraction": "8000", 
                          "transformation": "8001",
                          "storage": "8002", 
                          "workflow": "8003",
                          "configuration": "8004"}.get(service_name, "8000"))
    
    # Check if running in Kubernetes
    namespace = os.environ.get("KUBERNETES_NAMESPACE", "default")
    
    if "KUBERNETES_SERVICE_HOST" in os.environ:
        return f"http://{service_name}.{namespace}.svc.cluster.local:{port}"
    else:
        # Local development
        return f"http://{host}:{port}"
