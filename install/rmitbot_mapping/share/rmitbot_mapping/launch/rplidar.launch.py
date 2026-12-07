import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_mapping = get_package_share_directory('rmitbot_mapping')
    filter_config = os.path.join(pkg_mapping, 'config', 'laser_filter.yaml')
    return LaunchDescription([

        Node(
            package=    'rplidar_ros',
            executable= 'rplidar_composition',
            output=     'screen',
            parameters=[{
                # 'serial_port': '/dev/ttyUSB1',
                'serial_port': '/dev/rplidar',
                'frame_id': 'laser_link',
                'angle_compensate': True,
                'scan_mode': 'Standard', 
                'use_sim_time': False, # This is important for simulation/hardware
            }]
        ),

        Node(
            package='laser_filters',
            executable='scan_to_scan_filter_chain',
            output='screen',
            parameters=[filter_config, {'use_sim_time': False}],
            remappings=[
                ('scan', '/scan'),
                ('scan_filtered', '/scan_filtered')
            ]
        )
    ])