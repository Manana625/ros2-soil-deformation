
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random


class SensorSimulator(Node):

    def __init__(self):
        super().__init__('sensor_simulator')

        self.publisher = self.create_publisher(
            Float32,
            '/soil_depth',
            10
        )

        self.timer = self.create_timer(1.0, self.publish_measurement)

        self.measurement_count = 0

        self.get_logger().info('Soil depth sensor simulator started')

    def publish_measurement(self):
        msg = Float32()

        # Simulate the machine moving across different soil conditions
        if self.measurement_count < 10:
            soil_type = 'Firm soil'
            base_depth = 0.02

        elif self.measurement_count < 20:
            soil_type = 'Moderately soft soil'
            base_depth = 0.06

        else:
            soil_type = 'Very soft soil'
            base_depth = 0.12

        # Add small random measurement variations
        msg.data = random.uniform(
            base_depth - 0.01,
            base_depth + 0.01
        )

        self.publisher.publish(msg)

        self.get_logger().info(
            f'{soil_type} | Soil depth: {msg.data:.3f} m'
        )

        self.measurement_count += 1


def main(args=None):
    rclpy.init(args=args)

    node = SensorSimulator()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
