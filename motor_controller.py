#!/usr/bin/env python3
"""Hardware-neutral motor command interface."""
class MotorController:
    def __init__(self, max_speed=1.0):
        self.max_speed = abs(max_speed)
        self.last_commands = [0.0] * 4

    def set_wheel_speeds(self, speeds):
        if len(speeds) != 4:
            raise ValueError("Expected four wheel speeds.")
        self.last_commands = [
            max(-self.max_speed, min(self.max_speed, float(s)))
            for s in speeds
        ]

    def stop(self):
        self.last_commands = [0.0] * 4
