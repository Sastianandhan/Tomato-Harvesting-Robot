#!/usr/bin/env python3
"""High-level tomato harvesting sequence."""
import time
from arm_control import ArmController
from gripper_control import GripperController


class TomatoHarvester:
    def __init__(self):
        self.arm = ArmController()
        self.gripper = GripperController()

    def harvest(self, target_xyz):
        x, y, z = target_xyz["x"], target_xyz["y"], target_xyz["z"]

        self.gripper.open()
        self.arm.move_to_pose(x, y, z)

        time.sleep(0.5)
        self.gripper.close()

        time.sleep(0.5)
        self.arm.home()
        self.gripper.open()

        return True


if __name__ == "__main__":
    print("TomatoHarvester module loaded.")
