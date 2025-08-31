from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, Any
import os
import yaml

app = FastAPI(title="Configuration Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIGS_DIR = os.path.join(BASE_DIR, "configs")
os.makedirs(CONFIGS_DIR, exist_ok=True)

@app.get("/health")
def health():
    return {"status": "healthy", "service": "configuration"}

@app.get("/api/v1/configs")
def list_configs():
    configs = []
    for name in os.listdir(CONFIGS_DIR):
        if name.endswith(".yaml"):
            with open(os.path.join(CONFIGS_DIR, name), "r") as f:
                data = yaml.safe_load(f) or {}
                configs.append({"name": data.get("name") or name.replace(".yaml", ""), **data})
    return {"configs": configs}

@app.get("/api/v1/configs/{name}")
def get_config(name: str):
    path = os.path.join(CONFIGS_DIR, f"{name}.yaml")
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail=f"Config '{name}' not found")
    with open(path, "r") as f:
        return yaml.safe_load(f) or {}
