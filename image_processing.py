#!/usr/bin/env python3
"""Reusable image preprocessing utilities."""
import cv2
import numpy as np


def resize_frame(frame, width=640, height=480):
    return cv2.resize(frame, (width, height), interpolation=cv2.INTER_LINEAR)


def normalize_frame(frame):
    return cv2.normalize(frame, None, 0, 255, cv2.NORM_MINMAX)


def blur_frame(frame, kernel_size=5):
    return cv2.GaussianBlur(frame, (kernel_size, kernel_size), 0)


def center_of_bbox(bbox):
    return ((bbox["x1"] + bbox["x2"]) // 2,
            (bbox["y1"] + bbox["y2"]) // 2)
