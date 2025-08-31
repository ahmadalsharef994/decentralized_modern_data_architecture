from fastapi import APIRouter

router = APIRouter()

@router.get("/transformers")
async def list_transformers():
    return {"transformers": [
        {"id": "basic-clean", "name": "Basic Cleaner", "description": "Simple whitespace and field normalizer"}
    ]}
