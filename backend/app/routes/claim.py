from fastapi import APIRouter, HTTPException
from typing import List
from ..models.claim import Claim
from ..services.claim_service import ClaimService

router = APIRouter()
service = ClaimService()

@router.post("/", response_model=Claim)
async def create_claim(claim: Claim):
    return service.create_claim(claim)

@router.get("/", response_model=List[Claim])
async def list_claims():
    return service.list_claims()

@router.get("/{claim_id}", response_model=Claim)
async def get_claim(claim_id: int):
    claim = service.get_claim(claim_id)
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")
    return claim
