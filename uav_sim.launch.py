from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='uav_drone', executable='uav_controller'),
        Node(package='uav_drone', executable='battery_monitor'),
        Node(package='uav_drone', executable='swarm_manager'),
        Node(package='uav_drone', executable='failure_detector'),
        Node(package='uav_drone', executable='secure_comm'),
        Node(package='uav_drone', executable='data_bridge'),
    ])
