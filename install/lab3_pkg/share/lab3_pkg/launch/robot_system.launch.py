from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():
    mode = LaunchConfiguration('mode')

    # Вычисляем параметры прямо в подстановках
    frequency = PythonExpression([
        "20.0 if '", mode, "' == 'fast' else 5.0"
    ])
    threshold = PythonExpression([
        "50 if '", mode, "' == 'fast' else 150"
    ])
    topic = PythonExpression([
        "'/even_numbers_fast' if '", mode, "' == 'fast' else '/even_numbers_slow'"
    ])

    return LaunchDescription([
        DeclareLaunchArgument(
            'mode',
            default_value='slow',
            choices=['fast', 'slow'],
            description='Режим: fast (20 Гц, порог 50) или slow (5 Гц, порог 150)',
        ),
        Node(
            package='lab3_pkg',
            executable='even_printer',
            name='even_pub',
            output='screen',
            emulate_tty=True,
            parameters=[{
                'publish_frequency': frequency,
                'overflow_threshold': threshold,
                'topic_name': topic,
            }],
        ),
        Node(
            package='lab3_pkg',
            executable='overflow_listener',
            name='overflow_listener',
            output='screen',
            emulate_tty=True,
            parameters=[{
                'overflow_topic': '/overflow_chat',
            }],
        ),
    ])