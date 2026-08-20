#!/usr/bin/env python3
"""YOLOv8 tomato detection module for the Tomato Harvesting Robot."""
from pathlib import Path
from typing import List, Dict, Union
import cv2
import numpy as np

try:
    from ultralytics import YOLO
except ImportError:
    YOLO = None


class TomatoDetector:
    def __init__(self, model_path: Union[str, Path], confidence_threshold=0.50,
                 iou_threshold=0.45, device="0"):
        if YOLO is None:
            raise ImportError("Install ultralytics before using TomatoDetector.")
        self.model_path = Path(model_path)
        if not self.model_path.exists():
            raise FileNotFoundError(f"YOLO model not found: {self.model_path}")
        self.model = YOLO(str(self.model_path))
        self.confidence_threshold = confidence_threshold
        self.iou_threshold = iou_threshold
        self.device = device

    def detect(self, frame: np.ndarray) -> List[Dict]:
        results = self.model.predict(
            source=frame, conf=self.confidence_threshold,
            iou=self.iou_threshold, device=self.device, verbose=False
        )
        detections = []
        for result in results:
            if result.boxes is None:
                continue
            for box, conf, cls_id in zip(
                result.boxes.xyxy.cpu().numpy(),
                result.boxes.conf.cpu().numpy(),
                result.boxes.cls.cpu().numpy().astype(int)
            ):
                x1, y1, x2, y2 = box.astype(int)
                detections.append({
                    "class_id": int(cls_id),
                    "confidence": float(conf),
                    "bbox": {"x1": int(x1), "y1": int(y1), "x2": int(x2), "y2": int(y2)},
                    "center": {"x": int((x1+x2)/2), "y": int((y1+y2)/2)}
                })
        return detections

    @staticmethod
    def draw_detections(frame, detections):
        output = frame.copy()
        for d in detections:
            b = d["bbox"]
            cv2.rectangle(output, (b["x1"], b["y1"]), (b["x2"], b["y2"]), (0,255,0), 2)
            cv2.circle(output, (d["center"]["x"], d["center"]["y"]), 5, (0,0,255), -1)
            cv2.putText(output, f"Tomato {d['confidence']:.2f}",
                        (b["x1"], max(20,b["y1"]-10)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
        return output


if __name__ == "__main__":
    print("TomatoDetector module. Use TomatoDetector(model_path=...) from your ROS node.")
