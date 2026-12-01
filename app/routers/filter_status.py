"""Filter equipment by status endpoint."""
from fastapi import APIRouter, HTTPException
from app.models.equipment import Equipment
from app.repositories import store
from app.services.validators import validate_status

router = APIRouter(tags=["Equipment"])

@router.get("/equipments/filter/status", response_model=list[Equipment])
def filter_by_status(status: str):
    """Return items with the requested validated status."""
    try:
        cleaned = validate_status(status)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return [item for item in store.list_equipments()
            if item["status"] == cleaned]