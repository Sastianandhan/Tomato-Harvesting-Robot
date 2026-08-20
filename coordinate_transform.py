#!/usr/bin/env python3
"""Camera pixel/depth to 3D coordinate conversion."""
import math


def pixel_to_camera_xyz(u, v, depth_m, fx, fy, cx, cy):
    if depth_m is None or depth_m <= 0:
        return None
    x = (u - cx) * depth_m / fx
    y = (v - cy) * depth_m / fy
    z = depth_m
    return {"x": x, "y": y, "z": z}


def distance_3d(point):
    return math.sqrt(point["x"]**2 + point["y"]**2 + point["z"]**2)
