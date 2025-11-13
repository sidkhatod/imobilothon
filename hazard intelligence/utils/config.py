import os

# -----------------------------
# PATH CONFIG
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_DIR = os.path.join(BASE_DIR, "..", "models")
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
LOG_DIR = os.path.join(BASE_DIR, "..", "logs")

os.makedirs(LOG_DIR, exist_ok=True)

# -----------------------------
# RISK SCORING PARAMETERS
# -----------------------------
HAZARD_TYPE_WEIGHTS = {
    "pothole": 0.7,
    "speedbreaker": 0.2,
    "barricade": 0.9,
    "construction": 1.0,
    "unknown": 0.4,
}

ROAD_TYPE_WEIGHTS = {
    "highway": 1.3,
    "main": 1.0,
    "street": 0.8,
}

WEATHER_WEIGHTS = {
    "clear": 1.0,
    "rain": 1.5,
    "fog": 1.7,
    "storm": 2.0,
}

# -----------------------------
# INCIDENT CHAIN PARAMETERS
# -----------------------------
LSTM_INPUT_SIZE = 32
LSTM_HIDDEN_SIZE = 64
LSTM_NUM_LAYERS = 2

# -----------------------------
# GENERAL
# -----------------------------
DEFAULT_FRAME_SIZE = (640, 640)
TIMESTAMP_BUCKET = 3  # seconds
