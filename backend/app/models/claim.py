from pydantic import BaseModel, Field
from datetime import date

class Claim(BaseModel):
    id: Optional[int] = Field(None, description="Claim ID")
    traveler_id: int = Field(..., description="Reference to Traveler")
    policy_id: int = Field(..., description="Reference to InsurancePolicy")
    claim_date: date = Field(..., description="Date of claim submission")
    incident_description: str = Field(..., description="Description of incident")
    status: str = Field("submitted", description="Claim status: submitted, approved, rejected")
    amount: Optional[float] = Field(None, description="Approved claim amount")
