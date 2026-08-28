import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    # Package Shares
    pkg_robot_control = FindPackageShare('robot_control')

    # Launch Configurations
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    slam_params_file = LaunchConfiguration(
        'params_file',
        default=PathJoinSubstitution([
            pkg_robot_control,
            'config',
            'slam_toolbox_params.yaml'
        ])
    )

    # SLAM Toolbox Node (Online Async)
    slam_toolbox_node = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            slam_params_file,
            {'use_sim_time': use_sim_time}
        ],
        remappings=[
            ('/scan', '/scan')
        ]
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation (Gazebo) clock if true'
        ),
        DeclareLaunchArgument(
            'params_file',
            default_value=PathJoinSubstitution([
                pkg_robot_control,
                'config',
                'slam_toolbox_params.yaml'
            ]),
            description='Full path to the ROS 2 parameters file to use for the slam_toolbox node'
        ),
        slam_toolbox_node
    ])

