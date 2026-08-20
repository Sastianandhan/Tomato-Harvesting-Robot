#!/usr/bin/env python3
"""Gripper control abstraction."""
class GripperController:
    OPEN = "open"
    CLOSED = "closed"

    def __init__(self):
        self.state = self.OPEN

    def open(self):
        self.state = self.OPEN

    def close(self):
        self.state = self.CLOSED

    def get_state(self):
        return self.state
