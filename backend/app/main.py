from fastapi import FastAPI
from .routes import traveler, insurance_policy, claim

app = FastAPI(title="Travel Insurance Service API")

app.include_router(traveler.router, prefix="/traveler", tags=["Traveler"])
app.include_router(insurance_policy.router, prefix="/policy", tags=["InsurancePolicy"])
app.include_router(claim.router, prefix="/claim", tags=["Claim"])

@app.get("/")
async def root():
    return {"message": "Welcome to Travel Insurance Service API"}
