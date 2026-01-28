import rclpy
from rclpy.node import Node
import json

class DataBridge(Node):
    def __init__(self):
        super().__init__('data_bridge')
        self.timer = self.create_timer(2.0, self.publish_data)
        self.get_logger().info('Data Bridge started')

    def publish_data(self):
        data = {
            "uav_id": 1,
            "lat": 12.9716,
            "lon": 77.5946,
            "battery": 80
        }
        self.get_logger().info(json.dumps(data))

def main(args=None):
    rclpy.init(args=args)
    node = DataBridge()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
