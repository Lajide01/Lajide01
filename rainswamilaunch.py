from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='swarm_laser_defense',
            executable='drone_spawner',
            name='drone_spawner',
            output='screen'
        ),
        Node(
            package='swarm_laser_defense',
            executable='sensor_fusion_node',
            name='sensor_fusion',
            output='screen'
        ),
        Node(
            package='swarm_laser_defense',
            executable='swarm_controller',
            name='swarm_controller',
            output='screen'
        ),
        Node(
            package='swarm_laser_defense',
            executable='laser_targeting_node',
            name='laser_targeting',
            output='screen'
        ),
        Node(
            package='swarm_laser_defense',
            executable='visualizer_node',
            name='visualizer',
            output='screen'
        )
    ])
