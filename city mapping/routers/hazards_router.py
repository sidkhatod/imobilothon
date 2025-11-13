from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from mapping.database.connection import SessionLocal
from mapping.database.schemas import HazardCreate, HazardOut
from mapping.services.hazard_map_service import add_hazard_to_map, fetch_map_hazards

router = APIRouter(prefix="/hazards", tags=["Hazard Mapping"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=HazardOut)
def submit_hazard(hazard: HazardCreate, db: Session = Depends(get_db)):
    return add_hazard_to_map(db, hazard)

@router.get("/", response_model=list[HazardOut])
def get_hazards(db: Session = Depends(get_db)):
    return fetch_map_hazards(db)
