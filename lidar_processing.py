#!/usr/bin/env python3
"""RPLIDAR scan processing helpers."""
import math


def valid_ranges(ranges, range_min=0.05, range_max=12.0):
    return [r for r in ranges if math.isfinite(r) and range_min <= r <= range_max]


def minimum_distance(ranges, range_min=0.05, range_max=12.0):
    values = valid_ranges(ranges, range_min, range_max)
    return min(values) if values else float("inf")


def sector_minimum(scan, start_angle, end_angle):
    values = []
    angle = scan.angle_min
    for r in scan.ranges:
        if start_angle <= angle <= end_angle and math.isfinite(r):
            values.append(r)
        angle += scan.angle_increment
    return min(values) if values else float("inf")
