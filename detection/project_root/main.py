from src.backbone import SharedBackbone
from src.manager import HazardManager
from src.inference import preprocess_image
import json

# Load everything
backbone = SharedBackbone('yolov8s.pt')
manager = HazardManager(backbone, heads_dir='project_root/models/heads')

# Prepare input
img_t, img = preprocess_image('project_root/data/test_images/test1.jpg')

# Run inference
hazards = manager.infer(img_t)

# Display in readable JSON
print(json.dumps(hazards, indent=4))
