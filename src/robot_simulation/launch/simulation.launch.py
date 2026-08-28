import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    # Package Shares
    pkg_robot_simulation = FindPackageShare('robot_simulation')
    pkg_robot_description = FindPackageShare('robot_description')
    pkg_gazebo_ros = FindPackageShare('gazebo_ros')

    # File Paths
    world_path = PathJoinSubstitution([
        pkg_robot_simulation,
        'worlds',
        'aura_world.world'
    ])

    urdf_model_path = PathJoinSubstitution([
        pkg_robot_description,
        'urdf',
        'aura.urdf.xacro'
    ])

    rviz_config_path = PathJoinSubstitution([
        pkg_robot_description,
        'rviz',
        'aura.rviz'
    ])

    # Robot Description
    robot_description = Command(['xacro ', urdf_model_path])

    # Launch Configurations
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    use_rviz = LaunchConfiguration('rviz', default='false')

    # 1. Gazebo Launch (Server + GUI Client)
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([
                pkg_gazebo_ros,
                'launch',
                'gazebo.launch.py'
            ])
        ]),
        launch_arguments={'world': world_path}.items()
    )

    # 2. Robot State Publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description,
            'use_sim_time': use_sim_time
        }]
    )

    # 3. Spawn AURA Robot Entity in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        name='spawn_aura',
        output='screen',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'aura',
            '-x', '0.0',
            '-y', '0.0',
            '-z', '0.05'
        ]
    )

    # 4. Optional RViz2
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config_path],
        parameters=[{'use_sim_time': use_sim_time}],
        condition=IfCondition(use_rviz)
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation clock if true'
        ),
        DeclareLaunchArgument(
            'rviz',
            default_value='false',
            description='Launch RViz2 alongside Gazebo'
        ),
        gazebo,
        robot_state_publisher,
        spawn_entity,
        rviz
    ])

