#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from custom_msg.msg import MotorSensor
import random

class EncoderRead(Node):
    def __init__(self):
        super().__init__('encoder_pub')
        self.declare_parameter('pulse_per_rev', 600.0) #ppr
        self.publisher_ = self.create_publisher(MotorSensor, 'encoder/rpm', 10) #'encoder/rpm' = topic name
        self.timer = self.create_timer(0.5, self.timer_callback) #0.5 sec
        self.init_enc_val = 12000 

    def timer_callback(self):
        self.pulse_per_rev = self.get_parameter('pulse_per_rev').get_parameter_value().double_value
        self.change = random.randint(-500, 500) #+- 500
        self.init_enc_val += self.change
        self.rpm = self.init_enc_val / self.pulse_per_rev

        msg = MotorSensor()
        msg.rpm = self.rpm
        msg.direction = "forward"
        self.publisher_.publish(msg)

        self.get_logger().info(f"Encoder Read: {self.init_enc_val}")
        self.get_logger().info(f"PPR: {self.pulse_per_rev}")
        self.get_logger().info(f"RPM: {self.rpm}")

def main(args=None):
    rclpy.init(args=args) 
    node = EncoderRead()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()