from fastapi import APIRouter, HTTPException
from typing import List
from ..models.traveler import Traveler
from ..services.traveler_service import TravelerService

router = APIRouter()
service = TravelerService()

@router.post("/", response_model=Traveler)
async def create_traveler(traveler: Traveler):
    return service.create_traveler(traveler)

@router.get("/", response_model=List[Traveler])
async def list_travelers():
    return service.list_travelers()

@router.get("/{traveler_id}", response_model=Traveler)
async def get_traveler(traveler_id: int):
    traveler = service.get_traveler(traveler_id)
    if not traveler:
        raise HTTPException(status_code=404, detail="Traveler not found")
    return traveler
