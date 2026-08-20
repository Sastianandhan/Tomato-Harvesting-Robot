#!/usr/bin/env python3
"""High-level mobile-base controller."""
import rospy
from geometry_msgs.msg import Twist
from mecanum_controller import MecanumController
from motor_controller import MotorController


class RobotController:
    def __init__(self):
        self.kinematics = MecanumController()
        self.motors = MotorController()
        self.sub = rospy.Subscriber("/cmd_vel", Twist, self.cmd_callback, queue_size=10)

    def cmd_callback(self, msg):
        speeds = self.kinematics.wheel_speeds(
            msg.linear.x, msg.linear.y, msg.angular.z
        )
        self.motors.set_wheel_speeds(speeds)

    def stop(self):
        self.motors.stop()


if __name__ == "__main__":
    rospy.init_node("robot_controller")
    controller = RobotController()
    rospy.on_shutdown(controller.stop)
    rospy.spin()
