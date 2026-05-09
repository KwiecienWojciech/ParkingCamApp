import torch

from ultralytics import YOLO


class PlateDetector:
    def __init__(self, model_path):
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'

        self.model = YOLO(model_path)

        self.model.to(self.device)

    def detect_and_track(self, frame):
        return self.model.track(
            frame,
            persist=True,
            conf=0.45,
            verbose=False
        )