import os, torch
from src.heads import HazardHead

from src.formatter import generate_hazard_json

class HazardManager:
    def __init__(self, backbone, heads_dir='project_root/models/heads'):
        self.backbone = backbone.eval()
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        self.backbone.to(self.device)

        self.heads = {}
        for file in os.listdir(heads_dir):
            if file.endswith('.pt'):
                name = file.replace('_head.pt', '')
                head = HazardHead(in_channels=512)
                head.load_state_dict(torch.load(os.path.join(heads_dir, file), map_location=self.device))
                head.to(self.device).eval()
                self.heads[name] = head

        print(f"✅ Loaded heads: {list(self.heads.keys())}")

    def infer(self, img_tensor):
        all_hazards = []
        with torch.no_grad():
            feats = self.backbone(img_tensor.to(self.device))
            for name, head in self.heads.items():
                cls_pred, bbox_pred = head(feats)
                hazard_json = generate_hazard_json(name, cls_pred, bbox_pred)
                all_hazards.append(hazard_json)
        return all_hazards
