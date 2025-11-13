import os

class MappingConfig:
    DB_URL = os.getenv("MAPPING_DB_URL", "sqlite:///./hazard_map.db")

    # Mapbox / Google Maps API
    MAPBOX_TOKEN = os.getenv("MAPBOX_TOKEN", "")
    GOOGLE_MAPS_TOKEN = os.getenv("GOOGLE_MAPS_TOKEN", "")

    # Hazard persistence parameters
    PERSISTENCE_TIME_THRESHOLD = 6 * 60 * 60  # 6 hours
    RECURRING_THRESHOLD = 3  # hazard appearing 3+ times -> recurring
