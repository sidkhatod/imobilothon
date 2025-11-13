import numpy as np
from sklearn.ensemble import RandomForestRegressor

class HazardSeverityModel:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)

    def train(self, X, y):
        """Train the severity model"""
        self.model.fit(X, y)

    def predict(self, hazard_type, road_type, speed, weather):
        """Predict hazard severity score (0–1 scale)"""
        features = np.array([[hazard_type, road_type, speed, weather]])
        return float(self.model.predict(features))
