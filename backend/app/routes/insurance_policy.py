from fastapi import APIRouter, HTTPException
from typing import List
from ..models.insurance_policy import InsurancePolicy
from ..services.insurance_policy_service import InsurancePolicyService

router = APIRouter()
service = InsurancePolicyService()

@router.post("/", response_model=InsurancePolicy)
async def create_policy(policy: InsurancePolicy):
    return service.create_policy(policy)

@router.get("/", response_model=List[InsurancePolicy])
async def list_policies():
    return service.list_policies()

@router.get("/{policy_id}", response_model=InsurancePolicy)
async def get_policy(policy_id: int):
    policy = service.get_policy(policy_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    return policy
