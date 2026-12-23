# ROS 2-Based Soil Deformation Detection Prototype

A ROS 2 project exploring sensor simulation, image processing, and data analysis for soil monitoring in mobile machinery applications.

## Project Overview

This prototype combines simulated soil-depth measurements with image-based analysis of a forestry tire-track image.

It demonstrates how ROS 2 nodes can communicate through topics, process data, and collect measurements for further analysis.

## Features

- **Sensor Simulation:** Generates soil-depth measurements representing firm, moderately soft, and very soft soil conditions.
- **Image Processing:** Uses OpenCV to process a forestry tire-track image through grayscale conversion, Gaussian blurring, thresholding, ROI masking, morphological operations, and contour detection.
- **Data Logging:** Records simulated sensor measurements with timestamps in a CSV file.
- **ROS 2 Communication:** Uses publishers and subscribers to exchange sensor readings and image-analysis metrics.
- **Monitoring:** Combines the latest measurements and image-analysis results in a monitoring node.
- **Visualization:** Saves processed images, numerical metrics, and sensor measurement plots.

## System Architecture

The project consists of four ROS 2 nodes:

| Node | Function |
|---|---|
| `sensor_simulator` | Publishes simulated soil-depth measurements |
| `data_logger` | Saves measurements to CSV |
| `image_analyzer` | Processes the input image and publishes analysis metrics |
| `soil_monitor` | Receives and displays the latest measurements and image metrics |

All four nodes can be started using a single launch file.

## Technologies

- Python
- ROS 2
- OpenCV
- NumPy
- Pandas
- Matplotlib

## Image Processing Results

The current test run produced the following results:

| Metric | Result |
|---|---:|
| Total detected contours | 525 |
| Filtered contours | 36 |
| ROI area | 740,911 pixels |
| Detected area | 195,760 pixels |
| Detected area percentage | 26.42% |

The detected area percentage represents the proportion of the ROI covered by the filled filtered contour regions. It is an image-based metric, not a physical soil-deformation measurement.

## Sensor Simulation Results

The sensor simulator generated 82 measurements across three simulated soil conditions:

- Firm soil: approximately 0.02 m
- Moderately soft soil: approximately 0.06 m
- Very soft soil: approximately 0.12 m

The measurements are stored in `data/soil_measurements.csv`.

## Project Structure

```text
soil_deformation/
├── data/
│   └── soil_measurements.csv
├── images/
│   └── soil_tracks.jpg
├── launch/
│   └── soil_monitoring.launch.py
├── results/
│   ├── image_processing/
│   │   ├── blurred.jpg
│   │   ├── closed_roi.jpg
│   │   ├── detected_mask.jpg
│   │   ├── detected_regions_roi.jpg
│   │   ├── grayscale.jpg
│   │   ├── image_analysis_metrics.csv
│   │   ├── roi_mask.jpg
│   │   └── threshold_roi.jpg
│   └── soil_depth_plot.png
├── soil_deformation/
│   ├── data_logger.py
│   ├── image_analyzer.py
│   ├── image_processing.py
│   ├── sensor_simulator.py
│   └── soil_monitor.py
├── package.xml
├── setup.cfg
├── setup.py
└── README.md
```

## Running the Project

Source your ROS 2 installation and workspace:

```bash
source /opt/ros/lyrical/setup.bash
cd ~/ros2_ws
source install/setup.bash
```

Build the package:

```bash
colcon build --packages-select soil_deformation
source install/setup.bash
```

Launch the complete system:

```bash
ros2 launch soil_deformation soil_monitoring.launch.py
```

## Limitations

- Soil-depth measurements are simulated; no physical sensor hardware is connected.
- Image analysis uses a static test image.
- The image-based area metric does not represent calibrated physical soil deformation.
- The project uses classical computer vision techniques rather than a trained machine-learning model.
- Sensor measurements and image-analysis metrics are monitored together but are not physically correlated.

## Purpose

This project was developed as a practical learning exercise to explore ROS 2, Python, OpenCV, sensor-data simulation, and data analysis in the context of mobile machinery and soil monitoring.
