import rclpy                        # главная библиотека ROS 2
from rclpy.node import Node         # от неё наследуемся
from std_msgs.msg import Int32

class overflowListener(Node):

    def __init__(self):
        super().__init__('overflow_listener')

        self.declare_parameter('overflow_topic', '/overflow_chat')
        self.overflow_topic = self.get_parameter('overflow_topic').value

        self.subscription = self.create_subscription(
            Int32,
            self.overflow_topic,
            self.callback,
            10)

        self.get_logger().info("чекаю переполнение")

    def callback(self, msg):
        self.get_logger().info(f"Вон оно: {msg.data}")

def main():
    rclpy.init()                    # стартуем ROS 2
    node = overflowListener()               # создаём наш узел
    try:
        rclpy.spin(node)            # крутимся и ждём сообщений
    except KeyboardInterrupt:
        pass                        # Ctrl+C — нормально выходим
    finally:
        node.destroy_node()         # убираем узел
        rclpy.shutdown()            # завершаем ROS 2

if __name__ == '__main__':
    main()
