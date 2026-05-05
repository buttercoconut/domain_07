from typing import List, Dict
from ..models.insurance_policy import InsurancePolicy
from ..models.traveler import Traveler
from ..services.traveler_service import TravelerService

class InsurancePolicyService:
    def __init__(self):
        self._policies: Dict[int, InsurancePolicy] = {}
        self._next_id = 1
        self._traveler_service = TravelerService()

    def _calculate_premium(self, policy: InsurancePolicy) -> float:
        # Simple premium calculation based on duration and traveler age
        duration = (policy.end_date - policy.start_date).days
        traveler = self._traveler_service.get_traveler(policy.traveler_id)
        if not traveler:
            raise ValueError("Traveler not found for policy")
        age_factor = 1.0
        if traveler.age < 25:
            age_factor = 1.2
        elif traveler.age > 60:
            age_factor = 1.5
        base_rate = 0.05  # 5% of sum insured placeholder
        return round(duration * base_rate * age_factor, 2)

    def create_policy(self, policy: InsurancePolicy) -> InsurancePolicy:
        policy.id = self._next_id
        policy.premium = self._calculate_premium(policy)
        self._policies[self._next_id] = policy
        self._next_id += 1
        return policy

    def list_policies(self) -> List[InsurancePolicy]:
        return list(self._policies.values())

    def get_policy(self, policy_id: int) -> InsurancePolicy | None:
        return self._policies.get(policy_id)
