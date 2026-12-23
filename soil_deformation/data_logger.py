import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

import csv
import os
from datetime import datetime


class DataLogger(Node):

    def __init__(self):
        super().__init__('data_logger')

        # Create a runtime data directory
        data_dir = os.path.expanduser(
            '~/.ros/soil_deformation/data'
        )

        os.makedirs(data_dir, exist_ok=True)

        self.file_path = os.path.join(
            data_dir,
            'soil_measurements.csv'
        )

        self.file = open(
            self.file_path,
            'w',
            newline=''
        )

        self.csv_writer = csv.writer(self.file)

        # Write CSV column names
        self.csv_writer.writerow([
            'measurement_id',
            'timestamp',
            'soil_depth_m'
        ])

        self.measurement_count = 0

        # Subscribe to soil depth measurements
        self.subscription = self.create_subscription(
            Float32,
            '/soil_depth',
            self.save_measurement,
            10
        )

        self.get_logger().info(
            f'Data logger started. Saving to {self.file_path}'
        )

    def save_measurement(self, msg):

        self.measurement_count += 1

        timestamp = datetime.now().isoformat(
            timespec='seconds'
        )

        self.csv_writer.writerow([
            self.measurement_count,
            timestamp,
            msg.data
        ])

        self.file.flush()

        self.get_logger().info(
            f'Saved measurement {self.measurement_count}: '
            f'{msg.data:.3f} m'
        )

    def destroy_node(self):

        self.file.close()
        super().destroy_node()


def main(args=None):

    rclpy.init(args=args)

    node = DataLogger()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
