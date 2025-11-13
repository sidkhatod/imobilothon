from sqlalchemy.orm import Session
from mapping.database import models, schemas

def create_hazard(db: Session, hazard: schemas.HazardCreate):
    db_hazard = models.Hazard(
        hazard_type=hazard.hazard_type,
        latitude=hazard.latitude,
        longitude=hazard.longitude,
        heading=hazard.heading,
        speed=hazard.speed,
        bbox=hazard.bbox,
        image_embedding=hazard.image_embedding
    )
    db.add(db_hazard)
    db.commit()
    db.refresh(db_hazard)
    return db_hazard

def get_recent_hazards(db: Session, limit=50):
    return db.query(models.Hazard).order_by(models.Hazard.detected_at.desc()).limit(limit).all()

def update_hazard_recurring(db: Session, hazard_id: int, is_recurring: bool):
    hazard = db.query(models.Hazard).filter(models.Hazard.id == hazard_id).first()
    hazard.is_recurring = is_recurring
    hazard.occurrence_count += 1
    db.commit()
    db.refresh(hazard)
    return hazard
