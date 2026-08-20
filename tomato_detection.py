#!/usr/bin/env python3
"""ROS1 node that publishes tomato detections."""
import rospy
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from std_msgs.msg import String
import json
import cv2
from detect_tomato import TomatoDetector


class TomatoDetectionNode:
    def __init__(self):
        rospy.init_node("tomato_detection")
        model = rospy.get_param("~model_path", "models/best.pt")
        self.detector = TomatoDetector(
            model,
            rospy.get_param("~confidence", 0.50),
            rospy.get_param("~iou", 0.45),
            rospy.get_param("~device", "0")
        )
        self.bridge = CvBridge()
        self.pub = rospy.Publisher("tomato_detections", String, queue_size=10)
        self.image_pub = rospy.Publisher("tomato_detection/image", Image, queue_size=1)
        self.sub = rospy.Subscriber("camera/color/image_raw", Image, self.callback, queue_size=1)

    def callback(self, msg):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            detections = self.detector.detect(frame)
            self.pub.publish(json.dumps(detections))
            annotated = self.detector.draw_detections(frame, detections)
            self.image_pub.publish(self.bridge.cv2_to_imgmsg(annotated, "bgr8"))
        except Exception as exc:
            rospy.logerr_throttle(2.0, "Detection error: %s", exc)

    def run(self):
        rospy.spin()


if __name__ == "__main__":
    TomatoDetectionNode().run()
