import rclpy
from rclpy.node import Node
import datetime

class TickNode(Node):
    def __init__(self):
        super().__init__('tick_node')
        self.counter = 0
        self.timer = self.create_timer(5.0, self.tick)

    def tick(self):
        self.counter += 1
        currentTime = datetime.datetime.now().strftime("%H:%M:%S")
        self.get_logger().info(f'Время: {currentTime}')

def main(args=None):
    rclpy.init(args=args)
    node = TickNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()