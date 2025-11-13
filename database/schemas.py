from pydantic import BaseModel
from typing import Optional, List

class HazardCreate(BaseModel):
    hazard_type: str
    latitude: float
    longitude: float
    heading: Optional[float] = None
    speed: Optional[float] = None
    bbox: Optional[List[float]] = None
    image_embedding: Optional[list] = None

class HazardOut(BaseModel):
    id: int
    hazard_type: str
    latitude: float
    longitude: float
    is_recurring: bool
    occurrence_count: int

    class Config:
        orm_mode = True
