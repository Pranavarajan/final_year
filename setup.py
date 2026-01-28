from setuptools import setup, find_packages

package_name = 'uav_drone'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(),
    install_requires=['setuptools'],
    zip_safe=True,
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    entry_points={
        'console_scripts': [
            'uav_controller = uav_drone.uav_controller:main',
            'battery_monitor = uav_drone.battery_monitor:main',
            'swarm_manager = uav_drone.swarm_manager:main',
            'failure_detector = uav_drone.failure_detector:main',
            'secure_comm = uav_drone.secure_comm:main',
            'data_bridge = uav_drone.data_bridge:main',
        ],
    },
)
