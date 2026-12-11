import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32        


class even_printer(Node):
    def __init__(self):
        super().__init__('even_printer')         

        self.publisher = self.create_publisher(Int32, 'even_numbers', 10)
        self.overflow = self.create_publisher(Int32, 'overflow_chat', 10)

        self.number = 0

        self.timer = self.create_timer(0.1, self.timer_callback)

    def timer_callback(self):
        
        msg = Int32()
        msg.data = self.number

        
        self.publisher.publish(msg)
        self.get_logger().info(f'Публикую: {msg.data}')

        self.number += 2
        if self.number >= 100:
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
