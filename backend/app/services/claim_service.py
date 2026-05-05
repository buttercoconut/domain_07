from typing import List, Dict
from ..models.claim import Claim

class ClaimService:
    def __init__(self):
        self._claims: Dict[int, Claim] = {}
        self._next_id = 1

    def create_claim(self, claim: Claim) -> Claim:
        claim.id = self._next_id
        self._claims[self._next_id] = claim
        self._next_id += 1
        return claim

    def list_claims(self) -> List[Claim]:
        return list(self._claims.values())

    def get_claim(self, claim_id: int) -> Claim | None:
        return self._claims.get(claim_id)
