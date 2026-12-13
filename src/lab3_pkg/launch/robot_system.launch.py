from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='lab3_pkg',           # имя пакета
            executable='even_printer',
            name='even_pub',
            output='screen',
            parameters=[
                {'publish_frequency': 8.0},           # float
                {'overflow_threshold': 80},           # int
                {'topic_name': '/even_numbers_slow'}, # string
                {'overflow_topic': '/overflow_slow'},
                {'enable_logging': True},             # bool
            ],
        ),
        Node(
            package='lab3_pkg',
            executable='overflow_listener',
            name='overflow_listener',
            output='screen',
            parameters=[{'overflow_topic': '/overflow_slow'}]
            
        ),
    ]) 
