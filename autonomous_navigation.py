#!/usr/bin/env python3
"""ROS1 velocity controller with basic obstacle safety."""
import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class AutonomousNavigation:
    def __init__(self):
        rospy.init_node("autonomous_navigation")
        self.stop_distance = rospy.get_param("~stop_distance", 0.45)
        self.cmd_pub = rospy.Publisher("/cmd_vel", Twist, queue_size=10)
        self.scan_sub = rospy.Subscriber("/scan", LaserScan, self.scan_callback)
        self.blocked = False

    def scan_callback(self, scan):
        ranges = [r for r in scan.ranges if r == r and r > 0]
        self.blocked = bool(ranges) and min(ranges) < self.stop_distance

    def command(self, linear_x, angular_z):
        cmd = Twist()
        if self.blocked and linear_x > 0:
            linear_x = 0.0
        cmd.linear.x = linear_x
        cmd.angular.z = angular_z
        self.cmd_pub.publish(cmd)

    def stop(self):
        self.command(0.0, 0.0)

    def run(self):
        rospy.loginfo("Autonomous navigation node ready.")
        rospy.spin()


if __name__ == "__main__":
    AutonomousNavigation().run()
