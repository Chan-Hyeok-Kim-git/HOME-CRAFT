from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, LogInfo, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    robot_host = LaunchConfiguration("robot_host")

    robot_bringup = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution(
                [FindPackageShare("m0609_rg2_bringup"), "launch", "bringup.launch.py"]
            )
        ),
        launch_arguments={
            "mode": "real",
            "host": robot_host,
            "port": "12345",
            "model": "m0609",
        }.items(),
    )

    application_nodes = TimerAction(
        period=8.0,
        actions=[
            LogInfo(msg="Robot bringup wait completed. Starting HOME-CRAFT nodes."),
            Node(
                package="lego_cad_web",
                executable="lego_cad_web",
                name="lego_cad_web_server",
                output="screen",
            ),
            Node(
                package="lego_build",
                executable="homecraft_controller",
                name="homecraft_controller",
                output="screen",
            ),
        ],
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            "robot_host",
            description="IP address of the Doosan robot controller",
        ),
        robot_bringup,
        application_nodes,
    ])
