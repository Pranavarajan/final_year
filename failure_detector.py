import rclpy
from rclpy.node import Node
import random

class FailureDetector(Node):
    def __init__(self):
        super().__init__('failure_detector')
        self.timer = self.create_timer(4.0, self.detect_failure)
        self.get_logger().info('Failure Detector started')

    def detect_failure(self):
        if random.random() < 0.1:
            self.get_logger().error('UAV Failure Detected! Reassigning task...')
        else:
            self.get_logger().info('No failure detected')

def main(args=None):
    rclpy.init(args=args)
    node = FailureDetector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
