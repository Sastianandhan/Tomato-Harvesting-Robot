#!/usr/bin/env python3
"""Simple LiDAR obstacle detector."""
import math


class ObstacleDetector:
    def __init__(self, safety_distance=0.45):
        self.safety_distance = safety_distance

    def is_blocked(self, ranges):
        values = [r for r in ranges if math.isfinite(r) and r > 0]
        return bool(values) and min(values) < self.safety_distance

    def clearance(self, ranges):
        values = [r for r in ranges if math.isfinite(r) and r > 0]
        return min(values) if values else float("inf")
