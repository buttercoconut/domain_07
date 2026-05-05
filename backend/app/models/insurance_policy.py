from pydantic import BaseModel, Field
from datetime import date

class InsurancePolicy(BaseModel):
    id: Optional[int] = Field(None, description="Policy ID")
    traveler_id: int = Field(..., description="Reference to Traveler")
    product_id: int = Field(..., description="Insurance product reference")
    start_date: date = Field(..., description="Policy start date")
    end_date: date = Field(..., description="Policy end date")
    premium: float = Field(..., description="Calculated premium amount")
    status: str = Field("active", description="Policy status: active, cancelled, expired")
