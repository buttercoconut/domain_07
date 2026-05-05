from typing import List, Dict
from ..models.traveler import Traveler

class TravelerService:
    def __init__(self):
        self._travelers: Dict[int, Traveler] = {}
        self._next_id = 1

    def create_traveler(self, traveler: Traveler) -> Traveler:
        traveler.id = self._next_id
        self._travelers[self._next_id] = traveler
        self._next_id += 1
        return traveler

    def list_travelers(self) -> List[Traveler]:
        return list(self._travelers.values())

    def get_traveler(self, traveler_id: int) -> Traveler | None:
        return self._travelers.get(traveler_id)
