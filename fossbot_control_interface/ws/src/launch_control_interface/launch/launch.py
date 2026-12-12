from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, EqualsSubstitution
from launch.conditions import IfCondition
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():

    window_width = LaunchConfiguration('window_width')
    window_height = LaunchConfiguration('window_height')
    line_thickness = LaunchConfiguration('line_thickness')
    steering_mode = LaunchConfiguration('steering_mode')
    camera_source = LaunchConfiguration('camera_source')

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
            'window_width' : ParameterValue(window_width, value_type=int),
            'window_height' : ParameterValue(window_height, value_type=int),
            'line_thickness' : ParameterValue(line_thickness, value_type=int)
        }],
        condition=IfCondition(EqualsSubstitution(steering_mode, 'manual'))
    )
    camera = Node(
        package = 'display_interface',
        executable = 'camera',
        name = 'camera_node',
        parameters = [{
            'camera_source' : camera_source
        }]
    )
    odom = Node(
        package = 'display_interface',
        executable = 'odom',
        name = 'odom_plot_node'
    )
    lidar = Node(
        package = 'display_interface',
        executable = 'lidar',
        name = 'lidar_plot_node'
    )
    gesture = Node(
        package = 'gesture_control',
        executable = 'gesture_steering',
        name = 'gesture_node',
        condition=IfCondition(EqualsSubstitution(steering_mode, 'gesture'))
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'window_width',
            default_value = '512',
        ),
        DeclareLaunchArgument(
            'window_height',
            default_value = '512'
        ),
        DeclareLaunchArgument(
            'line_thickness',
            default_value = '5'
        ),
        DeclareLaunchArgument(
            'steering_mode',
            default_value='manual',
            choices=['manual', 'gesture'],
            description='Steering method of the fossbot'
        ),
        DeclareLaunchArgument(
            'camera_source',
            default_value='/camera/image_raw',
            description='Camera image source'
        ),
        window_control,
        odom,
        lidar,
        gesture,
        camera
    ])