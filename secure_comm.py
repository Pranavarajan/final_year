import rclpy
from rclpy.node import Node
import base64

class SecureComm(Node):
    def __init__(self):
        super().__init__('secure_comm')
        self.timer = self.create_timer(5.0, self.send_secure_msg)
        self.get_logger().info('Secure Communication started')

    def send_secure_msg(self):
        message = "UAV DATA"
        encrypted = base64.b64encode(message.encode()).decode()
        self.get_logger().info(f'Encrypted Message: {encrypted}')

def main(args=None):
    rclpy.init(args=args)
    node = SecureComm()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
