from inference.pipeline import HazardIntelligencePipeline
import numpy as np

if __name__ == "__main__":
    pipeline = HazardIntelligencePipeline()

    sample_input = {
        'hazard_type': 1,      # pothole
        'road_type': 2,        # highway
        'speed': 60,           # km/h
        'weather': 3,          # rainy
        'gps': [19.0760, 72.8777],
        'embedding': np.random.rand(128),
        'timestamp': '2025-11-14T00:45:00Z'
    }

    result = pipeline.run(sample_input)
    print(result)
