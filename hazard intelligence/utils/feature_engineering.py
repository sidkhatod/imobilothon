from .config import (
    HAZARD_TYPE_WEIGHTS,
    ROAD_TYPE_WEIGHTS,
    WEATHER_WEIGHTS
)

import numpy as np

# ---------------------------------------------
# ENCODERS
# ---------------------------------------------
def encode_hazard(hazard_type):
    return HAZARD_TYPE_WEIGHTS.get(hazard_type, HAZARD_TYPE_WEIGHTS["unknown"])

def encode_road_type(road):
    return ROAD_TYPE_WEIGHTS.get(road, 1.0)

def encode_weather(weather):
    return WEATHER_WEIGHTS.get(weather, 1.0)

# ---------------------------------------------
# SPEED FEATURES
# ---------------------------------------------
def normalize_speed(speed, max_speed=120):
    return min(speed / max_speed, 1.0)

# ---------------------------------------------
# FULL FEATURE VECTOR FOR RISK SCORING
# ---------------------------------------------
def build_feature_vector(hazard_type, road_type, speed, weather):
    return np.array([
        encode_hazard(hazard_type),
        encode_road_type(road_type),
        normalize_speed(speed),
        encode_weather(weather)
    ], dtype="float32")
