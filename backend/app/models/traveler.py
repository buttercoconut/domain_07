from pydantic import BaseModel, Field
from typing import Optional

class Traveler(BaseModel):
    id: Optional[int] = Field(None, description="Unique identifier")
    name: str = Field(..., description="Traveler's full name")
    email: str = Field(..., description="Email address")
    phone: str = Field(..., description="Contact phone number")
    passport_number: str = Field(..., description="Passport number")
    age: int = Field(..., description="Traveler's age")
    nationality: str = Field(..., description="Nationality")
    # Additional fields can be added as needed
