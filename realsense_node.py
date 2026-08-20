#!/usr/bin/env python3
"""ROS1 RealSense RGB/depth publisher wrapper."""
import rospy
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from camera_processing import RealSenseCamera


class RealSenseNode:
    def __init__(self):
        rospy.init_node("realsense_node")
        self.bridge = CvBridge()
        self.camera = RealSenseCamera(
            rospy.get_param("~width", 640),
            rospy.get_param("~height", 480),
            rospy.get_param("~fps", 30)
        )
        self.color_pub = rospy.Publisher("camera/color/image_raw", Image, queue_size=1)
        self.depth_pub = rospy.Publisher("camera/depth/image_raw", Image, queue_size=1)
        self.camera.start()

    def run(self):
        rate = rospy.Rate(rospy.get_param("~publish_rate", 30))
        while not rospy.is_shutdown():
            color, depth = self.camera.read()
            if color is not None:
                self.color_pub.publish(self.bridge.cv2_to_imgmsg(color, "bgr8"))
                self.depth_pub.publish(self.bridge.cv2_to_imgmsg(depth, "16UC1"))
            rate.sleep()
        self.camera.stop()


if __name__ == "__main__":
    RealSenseNode().run()
