#!/usr/bin/env python3
"""Depth utilities for tomato 3D localization."""
import numpy as np


def median_depth(depth_image, x, y, window=3):
    h, w = depth_image.shape[:2]
    x, y = int(x), int(y)
    x1, x2 = max(0, x-window), min(w, x+window+1)
    y1, y2 = max(0, y-window), min(h, y+window+1)
    values = depth_image[y1:y2, x1:x2]
    values = values[values > 0]
    return float(np.median(values)) if values.size else None


def depth_mm_to_m(depth_mm):
    return float(depth_mm) / 1000.0
