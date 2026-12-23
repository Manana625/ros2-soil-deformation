
import cv2
import os
import numpy as np
import csv

# Get project directory
package_dir = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Define paths
image_path = os.path.join(
    package_dir,
    'images',
    'soil_tracks.jpg'
)

output_dir = os.path.join(
    package_dir,
    'results',
    'image_processing'
)

os.makedirs(output_dir, exist_ok=True)

# Load original image
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Could not load image: {image_path}")
    exit()

print("Image loaded successfully!")

height, width = image.shape[:2]

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Gaussian blur
blurred = cv2.GaussianBlur(gray, (5, 5), 0)

# Apply thresholding
threshold_value = 90

_, binary = cv2.threshold(
    blurred,
    threshold_value,
    255,
    cv2.THRESH_BINARY_INV
)

# Create ROI mask
mask = np.zeros((height, width), dtype=np.uint8)

polygon = np.array([
    [250, 60],
    [970, 60],
    [1120, 900],
    [80, 900]
], dtype=np.int32)

cv2.fillPoly(mask, [polygon], 255)

# Apply ROI mask
roi_binary = cv2.bitwise_and(binary, mask)

# Apply morphological closing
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

print("Total detected contours:", len(contours))
print("Contours after filtering:", len(filtered_contours))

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

# Create a mask containing only filtered regions
detected_mask = np.zeros((height, width), dtype=np.uint8)

cv2.drawContours(
    detected_mask,
    filtered_contours,
    -1,
    255,
    thickness=cv2.FILLED
)

# Calculate detected pixel area
detected_area = cv2.countNonZero(detected_mask)

# Calculate percentage
area_percentage = (
    detected_area / roi_area
) * 100 if roi_area > 0 else 0.0

print("\n--- Image Analysis Results ---")
print(f"ROI area: {roi_area} pixels")
print(f"Detected area: {detected_area} pixels")
print(f"Detected area percentage: {area_percentage:.2f}%")

# Save numerical results to CSV
csv_path = os.path.join(
    output_dir,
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
        len(filtered_contours),
        roi_area,
        detected_area,
        round(area_percentage, 2)
    ])

# Save processed images
cv2.imwrite(os.path.join(output_dir, 'grayscale.jpg'), gray)
cv2.imwrite(os.path.join(output_dir, 'blurred.jpg'), blurred)
cv2.imwrite(os.path.join(output_dir, 'roi_mask.jpg'), mask)
cv2.imwrite(os.path.join(output_dir, 'threshold_roi.jpg'), roi_binary)
cv2.imwrite(os.path.join(output_dir, 'closed_roi.jpg'), closed)
cv2.imwrite(os.path.join(output_dir, 'detected_regions_roi.jpg'), result)
cv2.imwrite(os.path.join(output_dir, 'detected_mask.jpg'), detected_mask)

print("\nAll processed images and metrics saved!")
