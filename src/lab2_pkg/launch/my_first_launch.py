from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='lab2_pkg',           # имя пакета
            executable='even_printer',
            name='even_pub',
            output='screen',
        ),
        Node(
            package='lab2_pkg',
            executable='overflow_listener',
            name='overflow_listener',
            output='screen',
        ),
    ]) 
