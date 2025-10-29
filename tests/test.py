import numpy as np
from skimage import io, color, measure
import matplotlib.pyplot as plt


# Load an image (replace with your image path)
image = io.imread('unnamed.jpg')

# Convert to HSV color space for easier color-based segmentation
hsv_image = color.rgb2hsv(image)

# Define a color range (e.g., for red objects)
# These values are illustrative and need adjustment based on your image
# Hue (0-1), Saturation (0-1), Value (0-1)
lower_red = np.array([0, 0.5, 0.5])
upper_red = np.array([0.1, 1.0, 1.0])

# Create a binary mask for red objects
red_mask = ((hsv_image[:, :, 0] >= lower_red[0]) & (hsv_image[:, :, 0] <= upper_red[0]) &
            (hsv_image[:, :, 1] >= lower_red[1]) & (hsv_image[:, :, 1] <= upper_red[1]) &
            (hsv_image[:, :, 2] >= lower_red[2]) & (hsv_image[:, :, 2] <= upper_red[2]))

# Label connected components in the red mask
labeled_red_objects = measure.label(red_mask)

# Count the number of red objects (excluding background label 0)
num_red_objects = np.max(labeled_red_objects)

print(f"Number of red objects: {num_red_objects}")

# Visualize the labeled objects (optional)
plt.imshow(labeled_red_objects, cmap='nipy_spectral')
plt.title(f'Labeled Red Objects ({num_red_objects} found)')
plt.savefig('labeled_red_objects.png')
plt.close()