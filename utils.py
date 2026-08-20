#!/usr/bin/env python3
"""General computer-vision helpers."""
import math


def clamp(value, low, high):
    return max(low, min(high, value))


def distance_2d(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])


def select_highest_confidence(detections):
    return max(detections, key=lambda d: d["confidence"]) if detections else None
