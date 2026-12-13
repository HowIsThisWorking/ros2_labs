import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32        


class even_printer(Node):
    def __init__(self):
        super().__init__('even_printer')

        self.declare_parameter('publish_frequency', 10.0)   # Гц
        self.declare_parameter('overflow_threshold', 100)
        self.declare_parameter('topic_name', '/even_numbers')
        self.declare_parameter('enable_logging', True)
        self.declare_parameter('overflow_topic', '/overflow_chat')

    # Читаем их
        self.freq = self.get_parameter('publish_frequency').value
        self.threshold = self.get_parameter('overflow_threshold').value
        self.topic = self.get_parameter('topic_name').value         
        self.overflow_topic = self.get_parameter('overflow_topic').value

        self.publisher = self.create_publisher(Int32, self.topic, 10)
        self.overflow = self.create_publisher(Int32, self.overflow_topic, 10) 

        self.number = 0

        self.timer = self.create_timer(1/self.freq, self.timer_callback)

    def timer_callback(self):
        
        msg = Int32()
        msg.data = self.number

        
        self.publisher.publish(msg)
        self.get_logger().info(f'Публикую: {msg.data}')

        self.number += 2
        if self.number >= self.threshold:
            overflow_msg = Int32()
            overflow_msg.data = self.number
            self.overflow.publish(overflow_msg)
            self.number = 0


def main(args=None):
    rclpy.init(args=args)
    node = even_printer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
