from models.severity_model import HazardSeverityModel
from models.incident_chain_model import IncidentChainModel
from models.signature_fingerprint import HazardSignature
import torch
import numpy as np

class HazardIntelligencePipeline:
    def __init__(self, severity_model_path=None, chain_model_path=None):
        self.severity_model = HazardSeverityModel()
        self.chain_model = IncidentChainModel()

        if severity_model_path:
            # Load pre-trained sklearn model
            import joblib
            self.severity_model.model = joblib.load(severity_model_path)

        if chain_model_path:
            self.chain_model.load_state_dict(torch.load(chain_model_path))

    def run(self, hazard_input):
        """
        hazard_input = {
            'hazard_type': 2,
            'road_type': 1,
            'speed': 45,
            'weather': 3,
            'gps': [28.6, 77.2],
            'embedding': np.array([...]),
            'timestamp': '2025-11-14T00:45:00Z'
        }
        """
        severity = self.severity_model.predict(
            hazard_input['hazard_type'],
            hazard_input['road_type'],
            hazard_input['speed'],
            hazard_input['weather']
        )

        seq = torch.randn(1, 10, 8)  # placeholder for temporal sequence
        compounded_risk = float(self.chain_model(seq).item())

        signature = HazardSignature.generate(
            hazard_input['gps'], hazard_input['embedding'], hazard_input['timestamp']
        )

        return {
            "severity_score": severity,
            "compounded_risk": compounded_risk,
            "signature": signature
        }
