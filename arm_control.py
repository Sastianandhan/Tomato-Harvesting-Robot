#!/usr/bin/env python3
"""Hardware-neutral Ro Arm M1 command interface."""
import math


class ArmController:
    def __init__(self):
        self.joint_targets = []

    def set_joint_targets(self, joint_angles_rad):
        self.joint_targets = [float(a) for a in joint_angles_rad]

    def move_to_pose(self, x, y, z):
        # Replace with the actual Ro Arm M1 API/driver commands.
        return {"x": x, "y": y, "z": z}

    def home(self):
        self.joint_targets = [0.0] * 6
