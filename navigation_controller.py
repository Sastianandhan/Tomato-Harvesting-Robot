#!/usr/bin/env python3
"""Navigation control helpers."""
import math


def normalize_angle(angle):
    while angle > math.pi:
        angle -= 2 * math.pi
    while angle < -math.pi:
        angle += 2 * math.pi
    return angle


def proportional_heading_control(target_heading, current_heading, gain=1.0):
    return gain * normalize_angle(target_heading - current_heading)
