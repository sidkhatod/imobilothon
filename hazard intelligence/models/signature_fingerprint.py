import hashlib
import json

class HazardSignature:
    @staticmethod
    def generate(gps, embedding, timestamp):
        """Creates a unique signature for a hazard instance"""
        payload = {
            "gps": gps,
            "embedding": embedding.tolist() if hasattr(embedding, "tolist") else embedding,
            "timestamp": timestamp
        }
        encoded = json.dumps(payload, sort_keys=True).encode()
        return hashlib.sha256(encoded).hexdigest()
