import logging
import time
import hashlib
from datetime import datetime
from math import radians, cos, sin, asin, sqrt

# --------------------------------
# LOGGER
# --------------------------------
def get_logger(name="app", level=logging.INFO):
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        fmt = "[%(asctime)s] [%(levelname)s] %(message)s"
        formatter = logging.Formatter(fmt, "%Y-%m-%d %H:%M:%S")

        sh = logging.StreamHandler()
        sh.setFormatter(formatter)
        logger.addHandler(sh)

    return logger


# --------------------------------
# TIME HELPERS
# --------------------------------
def now_ts():
    return int(time.time())

def bucket_timestamp(ts, bucket=3):
    return ts // bucket

def format_ts(ts):
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")


# --------------------------------
# GPS HELPERS
# --------------------------------
def haversine(lat1, lon1, lat2, lon2):
    """Return distance in meters."""
    R = 6371000
    dlat = radians(lat2-lat1)
    dlon = radians(lon2-lon1)
    lat1 = radians(lat1)
    lat2 = radians(lat2)

    a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
    return 2 * R * asin(sqrt(a))


# --------------------------------
# HASHING HELPERS
# --------------------------------
def hash_embedding(embedding):
    emb_bytes = embedding.tobytes()
    return hashlib.md5(emb_bytes).hexdigest()[:16]
