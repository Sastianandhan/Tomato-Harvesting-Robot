#!/usr/bin/env python3
"""Basic import/system sanity test."""
from pathlib import Path


def check_structure():
    required = [
        "vision/detect_tomato.py",
        "vision/camera_processing.py",
        "sensors/depth_processing.py",
        "sensors/lidar_processing.py",
        "navigation/autonomous_navigation.py",
        "hardware/mecanum_controller.py",
        "manipulation/inverse_kinematics.py",
        "manipulation/gripper_control.py",
    ]
    missing = [p for p in required if not Path(p).exists()]
    return missing


if __name__ == "__main__":
    missing = check_structure()
    print("System structure OK." if not missing else "Missing files:")
    for item in missing:
        print(" -", item)
