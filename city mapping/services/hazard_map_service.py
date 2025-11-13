from sqlalchemy.orm import Session
from mapping.database.crud_hazard import create_hazard, get_recent_hazards
from mapping.services.persistence_tracker import track_persistence

def add_hazard_to_map(db: Session, hazard_data):
    hazard = create_hazard(db, hazard_data)
    hazard = track_persistence(db, hazard)
    return hazard

def fetch_map_hazards(db: Session):
    return get_recent_hazards(db)
