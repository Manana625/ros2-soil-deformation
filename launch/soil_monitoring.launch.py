from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package='soil_deformation',
            executable='data_logger',
            name='data_logger',
            output='screen'
        ),

        Node(
            package='soil_deformation',
            executable='sensor_simulator',
            name='sensor_simulator',
            output='screen'
        ),

        Node(
            package='soil_deformation',
            executable='image_analyzer',
            name='image_analyzer',
            output='screen'
        ),

        Node(
            package='soil_deformation',
            executable='soil_monitor',
            name='soil_monitor',
            output='screen'
        ),

    ])
