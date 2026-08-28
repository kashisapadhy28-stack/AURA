from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    nav2_bringup_dir = FindPackageShare("nav2_bringup")

    navigation_launch = PathJoinSubstitution(
        [
            nav2_bringup_dir,
            "launch",
            "navigation_launch.py",
        ]
    )

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(navigation_launch),
            launch_arguments={
                "params_file": PathJoinSubstitution([
                    FindPackageShare("robot_control"),
                    "config",
                    "nav2",
                    "nav2_params.yaml",
                ]),
                "use_sim_time": "true",
            }.items(),
        )
    ])