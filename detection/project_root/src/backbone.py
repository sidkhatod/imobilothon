import torch
import torch.nn as nn
from ultralytics import YOLO

class SharedBackbone(nn.Module):
    def __init__(self, model_path='models/backbone/yolov8s.pt'):
        super().__init__()
        base_model = YOLO(model_path).model
        self.backbone = base_model.model[:10]
        for p in self.backbone.parameters():
            p.requires_grad = False

    def forward(self, x):
        return self.backbone(x)
