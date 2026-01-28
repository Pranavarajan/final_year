import rclpy
from rclpy.node import Node

class BatteryMonitor(Node):
    def __init__(self):
        super().__init__('battery_monitor')
        self.battery = 100
        self.timer = self.create_timer(1.5, self.update_battery)
        self.get_logger().info('Battery Monitor started')

    def update_battery(self):
        self.battery -= 5
        if self.battery > 30:
            self.get_logger().info(f'Battery: {self.battery}%')
        elif self.battery > 15:
            self.get_logger().warning(f'Low Battery: {self.battery}%')
        else:
            self.get_logger().error(f'CRITICAL Battery: {self.battery}%')
            self.battery = 100

def main(args=None):
    rclpy.init(args=args)
    node = BatteryMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
