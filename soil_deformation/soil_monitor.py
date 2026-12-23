import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32, Int32


class SoilMonitor(Node):

    def __init__(self):
        super().__init__('soil_monitor')

        # Store the latest measurements
        self.soil_depth = None
        self.contour_count = None
        self.area_percentage = None

        # Subscribe to soil depth
        self.depth_subscription = self.create_subscription(
            Float32,
            '/soil_depth',
            self.depth_callback,
            10
        )

        # Subscribe to detected contour count
        self.contour_subscription = self.create_subscription(
            Int32,
            '/detected_contour_count',
            self.contour_callback,
            10
        )

        # Subscribe to detected area percentage
        self.area_subscription = self.create_subscription(
            Float32,
            '/detected_area_percentage',
            self.area_callback,
            10
        )

        # Print monitoring summary every 3 seconds
        self.timer = self.create_timer(
            3.0,
            self.publish_summary
        )

        self.get_logger().info(
            'Soil monitoring node started. Waiting for measurements...'
        )

    def depth_callback(self, msg):
        self.soil_depth = msg.data

    def contour_callback(self, msg):
        self.contour_count = msg.data

    def area_callback(self, msg):
        self.area_percentage = msg.data

    def publish_summary(self):

        # Wait until all three measurements are received
        if (
            self.soil_depth is None
            or self.contour_count is None
            or self.area_percentage is None
        ):
            self.get_logger().info(
                'Waiting for all measurements...'
            )
            return

        self.get_logger().info(
            '\n--- SOIL MONITORING SUMMARY ---\n'
            f'Soil depth: {self.soil_depth:.3f} m\n'
            f'Detected contours: {self.contour_count}\n'
            f'Detected area: {self.area_percentage:.2f}%\n'
            '--------------------------------'
        )


def main(args=None):

    rclpy.init(args=args)

    node = SoilMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
