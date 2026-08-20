#!/usr/bin/env python3
"""Planar 2-link inverse kinematics example for arm positioning."""
import math


def solve_2link(x, z, link1, link2, elbow_up=False):
    distance_sq = x*x + z*z
    cos_q2 = (distance_sq - link1**2 - link2**2) / (2*link1*link2)
    if not -1.0 <= cos_q2 <= 1.0:
        raise ValueError("Target is outside the reachable workspace.")
    q2 = math.acos(cos_q2)
    if elbow_up:
        q2 = -q2
    q1 = math.atan2(z, x) - math.atan2(
        link2*math.sin(q2),
        link1 + link2*math.cos(q2)
    )
    return q1, q2


def deg(rad):
    return math.degrees(rad)
