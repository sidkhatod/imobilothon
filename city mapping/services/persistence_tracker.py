from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from mapping.config import MappingConfig
from mapping.database.models import Hazard
from mapping.database.crud_hazard import update_hazard_recurring

def track_persistence(db: Session, hazard: Hazard):
    # Find hazards within radius (simple bounding box check)
    radius = 0.0004  # ~40m

    similar = db.query(Hazard).filter(
        Hazard.hazard_type == hazard.hazard_type,
        abs(Hazard.latitude - hazard.latitude) < radius,
        abs(Hazard.longitude - hazard.longitude) < radius
    ).all()

    # Count previous occurrences
    if len(similar) >= MappingConfig.RECURRING_THRESHOLD:
        update_hazard_recurring(db, hazard.id, True)

    return hazard
