#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from custom_msg.msg import MotorSensor

class VelocityCal(Node):
    def __init__(self):
        super().__init__('velcal_sub')
        self.declare_parameter('diameter', 0.1)
        self.subscription = self.create_subscription(
            MotorSensor,
            'encoder/rpm',
            self.listener_callback,10
        )
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.diameter = self.get_parameter('diameter').get_parameter_value().double_value
        self.rpm = msg.rpm
        msg.direction = msg.direction
        self.velocity = (self.rpm * 3.14 * self.diameter) / 60.0

        self.get_logger().info(f'Received RPM: {msg.data:.2f}')
        self.get_logger().info(f'Velocity: {self.velocity:.2f} m/s²')

def main(args=None):
    rclpy.init(args=args)
    node = VelocityCal()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()