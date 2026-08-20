#!/usr/bin/env python3
"""Mecanum wheel inverse kinematics."""
import math


class MecanumController:
    def __init__(self, wheel_radius=0.05, length=0.20, width=0.18):
        self.r = wheel_radius
        self.k = length + width

    def wheel_speeds(self, vx, vy, wz):
        r = self.r
        k = self.k
        return (
            (vx - vy - k*wz) / r,  # front-left
            (vx + vy + k*wz) / r,  # front-right
            (vx + vy - k*wz) / r,  # rear-left
            (vx - vy + k*wz) / r   # rear-right
        )
