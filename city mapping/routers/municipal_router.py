from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from mapping.database.connection import SessionLocal
from mapping.services.municipal_api_service import get_anonymized_hazard_feed

router = APIRouter(prefix="/municipal", tags=["Municipal Interface"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/hazards")
def municipal_feed(db: Session = Depends(get_db)):
    return {"hazards": get_anonymized_hazard_feed(db)}
