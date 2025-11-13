from sqlalchemy.orm import Session
from mapping.database.models import Hazard

def get_anonymized_hazard_feed(db: Session):
    hazards = db.query(Hazard).all()
    return [
        {
            "id": h.id,
            "type": h.hazard_type,
            "lat": h.latitude,
            "lon": h.longitude,
            "is_recurring": h.is_recurring,
        }
        for h in hazards
    ]
