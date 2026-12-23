import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32, Int32
from ament_index_python.packages import get_package_share_directory

import cv2
import os
import numpy as np
import csv


class ImageAnalyzer(Node):

    def __init__(self):
        super().__init__('image_analyzer')

        # Locate the installed package and original image
        package_share = get_package_share_directory(
            'soil_deformation'
        )

        self.image_path = os.path.join(
            package_share,
            'images',
            'soil_tracks.jpg'
        )

        # Save generated results in the ROS data directory
        self.output_dir = os.path.expanduser(
            '~/.ros/soil_deformation/results/image_processing'
        )

        os.makedirs(self.output_dir, exist_ok=True)

        # Publishers
        self.contour_publisher = self.create_publisher(
            Int32,
            '/detected_contour_count',
            10
        )

        self.area_publisher = self.create_publisher(
            Float32,
            '/detected_area_percentage',
            10
        )

        # Process image once
        self.analyze_image()

        # Publish results every second
        self.timer = self.create_timer(
            1.0,
            self.publish_results
        )

    def analyze_image(self):

        image = cv2.imread(self.image_path)

        if image is None:
            self.get_logger().error(
                f'Could not load image: {self.image_path}'
            )

            self.contour_count = 0
            self.area_percentage = 0.0
            return

        self.get_logger().info('Image loaded successfully!')

        height, width = image.shape[:2]

        # Convert to grayscale
        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        # Apply Gaussian blur
        blurred = cv2.GaussianBlur(
            gray,
            (5, 5),
            0
        )

        # Apply thresholding
        threshold_value = 90

        _, binary = cv2.threshold(
            blurred,
            threshold_value,
            255,
            cv2.THRESH_BINARY_INV
        )

        # Create ROI mask
        mask = np.zeros(
            (height, width),
            dtype=np.uint8
        )

        polygon = np.array([
            [250, 60],
            [970, 60],
            [1120, 900],
            [80, 900]
        ], dtype=np.int32)

        cv2.fillPoly(mask, [polygon], 255)

        # Apply ROI mask
        roi_binary = cv2.bitwise_and(
            binary,
            mask
        )

        # Morphological closing
        kernel = cv2.getStructuringElement(
            cv2.MORPH_RECT,
            (7, 7)
        )

        closed = cv2.morphologyEx(
            roi_binary,
            cv2.MORPH_CLOSE,
            kernel,
            iterations=1
        )

        # Detect contours
        contours, hierarchy = cv2.findContours(
            closed,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        # Filter small contours
        min_area = 500

        filtered_contours = [
            contour for contour in contours
            if cv2.contourArea(contour) > min_area
        ]

        self.contour_count = len(filtered_contours)

        # Draw filtered contours
        result = image.copy()

        cv2.drawContours(
            result,
            filtered_contours,
            -1,
            (0, 255, 0),
            2
        )

        # Calculate ROI pixel area
        roi_area = cv2.countNonZero(mask)

        # Create detected regions mask
        detected_mask = np.zeros(
            (height, width),
            dtype=np.uint8
        )

        cv2.drawContours(
            detected_mask,
            filtered_contours,
            -1,
            255,
            thickness=cv2.FILLED
        )

        # Calculate detected pixel area
        detected_area = cv2.countNonZero(
            detected_mask
        )

        # Calculate percentage
        self.area_percentage = (
            detected_area / roi_area
        ) * 100 if roi_area > 0 else 0.0

        self.get_logger().info(
            f'Image analysis complete: '
            f'{self.contour_count} contours, '
            f'{self.area_percentage:.2f}% detected area'
        )

        # Save numerical results
        csv_path = os.path.join(
            self.output_dir,
            'image_analysis_metrics.csv'
        )

        with open(csv_path, 'w', newline='') as file:
            writer = csv.writer(file)

            writer.writerow([
                'total_contours',
                'filtered_contours',
                'roi_area_pixels',
                'detected_area_pixels',
                'detected_area_percentage'
            ])

            writer.writerow([
                len(contours),
                self.contour_count,
                roi_area,
                detected_area,
                round(self.area_percentage, 2)
            ])

        # Save processed images
        cv2.imwrite(
            os.path.join(self.output_dir, 'grayscale.jpg'),
            gray
        )

        cv2.imwrite(
            os.path.join(self.output_dir, 'blurred.jpg'),
            blurred
        )

        cv2.imwrite(
            os.path.join(self.output_dir, 'roi_mask.jpg'),
            mask
        )

        cv2.imwrite(
            os.path.join(self.output_dir, 'threshold_roi.jpg'),
            roi_binary
        )

        cv2.imwrite(
            os.path.join(self.output_dir, 'closed_roi.jpg'),
            closed
        )

        cv2.imwrite(
            os.path.join(
                self.output_dir,
                'detected_regions_roi.jpg'
            ),
            result
        )

        cv2.imwrite(
            os.path.join(self.output_dir, 'detected_mask.jpg'),
            detected_mask
        )

        self.get_logger().info(
            f'Processed images and metrics saved to {self.output_dir}'
        )

    def publish_results(self):

        contour_msg = Int32()
        contour_msg.data = self.contour_count

        area_msg = Float32()
        area_msg.data = self.area_percentage

        self.contour_publisher.publish(contour_msg)
        self.area_publisher.publish(area_msg)


def main(args=None):

    rclpy.init(args=args)

    node = ImageAnalyzer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
