from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():

    window_width = LaunchConfiguration('window_width', default = '512')
    window_height = LaunchConfiguration('window_height', default = '512')
    line_thickness = LaunchConfiguration('line_thickness', default = '5')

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

        parameters = [{
            'window_width' : ParameterValue(LaunchConfiguration('window_width'), value_type=int),
            'window_height' : ParameterValue(LaunchConfiguration('window_height'), value_type=int),
            'line_thickness' : ParameterValue(LaunchConfiguration('line_thickness'), value_type=int)
        }]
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
        DeclareLaunchArgument(
            'window_width',
            default_value = '512'
        ),
        DeclareLaunchArgument(
            'window_height',
            default_value = '512'
        ),
        DeclareLaunchArgument(
            'line_thickness',
            default_value = '5'
        ),
        window_control,
        camera,
        plot
    ])