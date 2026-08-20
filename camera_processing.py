#!/usr/bin/env python3
"""Camera abstraction for RGB/depth processing."""
import numpy as np

try:
    import pyrealsense2 as rs
except ImportError:
    rs = None


class RealSenseCamera:
    def __init__(self, width=640, height=480, fps=30):
        if rs is None:
            raise ImportError("Install pyrealsense2 to use RealSenseCamera.")
        self.width, self.height, self.fps = width, height, fps
        self.pipeline = rs.pipeline()
        self.config = rs.config()
        self.config.enable_stream(rs.stream.color, width, height, rs.format.bgr8, fps)
        self.config.enable_stream(rs.stream.depth, width, height, rs.format.z16, fps)
        self.profile = None
        self.align = rs.align(rs.stream.color)

    def start(self):
        self.profile = self.pipeline.start(self.config)

    def read(self):
        frames = self.align.process(self.pipeline.wait_for_frames())
        color = frames.get_color_frame()
        depth = frames.get_depth_frame()
        if not color or not depth:
            return None, None
        return np.asanyarray(color.get_data()), np.asanyarray(depth.get_data())

    def stop(self):
        self.pipeline.stop()

    def depth_at_pixel(self, depth_frame, x, y):
        return float(depth_frame.get_distance(int(x), int(y)))
