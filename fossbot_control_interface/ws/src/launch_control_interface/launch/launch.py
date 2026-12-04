from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    window_control = Node(
        # The package where the node is located
        package='window_cmd_vel_pub',

        # The executable name of the node
        # (from the entry_points in setup.py)
        executable='window_control',

        # The name of the node 
        # (important if you want to run the same node
        # multiple times with different parameters)
        name='window_control_node',
    )
    camera = Node(
        package = 'display_interface',
        executable = 'camera',
        name = 'camera_node'
    )
    plot = Node(
        package = 'display_interface',
        executable = 'plot',
        name = 'plot_node'
    )
    return LaunchDescription([
        window_control,
        camera,
        plot
    ])