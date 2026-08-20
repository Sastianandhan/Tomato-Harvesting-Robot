#!/usr/bin/env python3
"""Simple waypoint navigation interface."""
import math


class WaypointNavigator:
    def __init__(self, position_tolerance=0.15, heading_tolerance=0.10):
        self.position_tolerance = position_tolerance
        self.heading_tolerance = heading_tolerance

    def distance_to_goal(self, x, y, gx, gy):
        return math.hypot(gx - x, gy - y)

    def reached(self, x, y, gx, gy):
        return self.distance_to_goal(x, y, gx, gy) <= self.position_tolerance
