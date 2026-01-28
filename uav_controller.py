import rclpy
from rclpy.node import Node
from uav_drone.q_learning import QLearningAgent

class UAVController(Node):
    def __init__(self):
        super().__init__('uav_controller')
        self.agent = QLearningAgent()
        self.state = 0
        self.timer = self.create_timer(2.0, self.control_loop)
        self.get_logger().info('UAV Controller started')

    def control_loop(self):
        action = self.agent.select_action(self.state)
        reward = 1
        next_state = (self.state + 1) % 5
        self.agent.update(self.state, action, reward, next_state)
        self.state = next_state
        self.get_logger().info(f'Action: {action}, State: {self.state}')

def main(args=None):
    rclpy.init(args=args)
    node = UAVController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
