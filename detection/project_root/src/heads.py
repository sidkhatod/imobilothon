import torch
import torch.nn as nn

class HazardHead(nn.Module):
    def __init__(self, in_channels=512, num_classes=1):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(in_channels, 256, 3, padding=1),
            nn.ReLU(),
            nn.Conv2d(256, 128, 3, padding=1),
            nn.ReLU()
        )
        self.cls = nn.Conv2d(128, num_classes, 1)
        self.reg = nn.Conv2d(128, 4, 1)

    def forward(self, f):
        f = self.conv(f)
        return self.cls(f), self.reg(f)
