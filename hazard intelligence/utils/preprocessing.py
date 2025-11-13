import numpy as np
from .helpers import get_logger
from .config import DEFAULT_FRAME_SIZE

logger = get_logger("preprocessing")

# ----------------------------------------------------
# FRAME PROCESSING
# ----------------------------------------------------
def resize_frame(frame, size=DEFAULT_FRAME_SIZE):
    import cv2
    return cv2.resize(frame, size)

def normalize_frame(frame):
    frame = frame.astype("float32") / 255.0
    return frame

# ----------------------------------------------------
# DETECTION PREPROCESSING
# ----------------------------------------------------
def prepare_detection(det):
    """
    det = {
        "bbox": [x1, y1, x2, y2],
        "confidence": 0.92,
        "class": "pothole",
        "embedding": np.array([...])
    }
    """
    if "bbox" not in det or len(det["bbox"]) != 4:
        logger.warning("Invalid detection format")
        return None

    det["embedding"] = det["embedding"].astype("float32")

    return det

# ----------------------------------------------------
# SEQUENCE PREPROCESSING (FOR LSTM)
# ----------------------------------------------------
def pad_sequence(seq, max_len=10, dim=32):
    """
    seq = list of feature vectors (variable length)
    """
    padded = np.zeros((max_len, dim))
    length = min(len(seq), max_len)
    padded[:length] = seq[:length]
    return padded, length
