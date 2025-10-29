
import numpy as np
import cv2
import os
import json
import datetime
import argparse
import warnings
warnings.filterwarnings("ignore")

def get_hsv_range_from_hex(hex_color, delta_h=10, delta_s=30, delta_v=30):
    """
    Given a hex color string, returns lower and upper HSV ranges as numpy arrays.
    """
    # Convert Hex to RGB
    r = int(hex_color[1:3], 16)
    g = int(hex_color[3:5], 16)
    b = int(hex_color[5:7], 16)
    # Convert RGB to HSV using OpenCV
    color_bgr = np.uint8([[[b, g, r]]])
    hsv_color = cv2.cvtColor(color_bgr, cv2.COLOR_BGR2HSV)[0][0]
    h, s, v = hsv_color
    lower = np.array([
        max(0, h - delta_h),
        max(0, s - delta_s),
        max(0, v - delta_v)
    ], np.uint8)
    upper = np.array([
        min(180, h + delta_h),
        min(255, s + delta_s),
        min(255, v + delta_v)
    ], np.uint8)
    return lower, upper

def processImage(image_source, hex_color, delta_h=10, delta_s=30, delta_v=30):
    imageFrame = cv2.imread(image_source)
    # Convert BGR to HSV colorspace
    hsvFrame = cv2.cvtColor(imageFrame, cv2.COLOR_BGR2HSV)

    # Set range for x color
    x_color_lower, x_color_upper = get_hsv_range_from_hex(hex_color,delta_h=delta_h, delta_s=delta_s, delta_v=delta_v)

    # define mask for x color
    x_color_mask = cv2.inRange(hsvFrame, x_color_lower, x_color_upper)

    # to detect only that particular color
    kernal = np.ones((5, 5), "uint8")

    # x color detection
    x_color_mask = cv2.dilate(x_color_mask, kernal)
    res_x_color = cv2.bitwise_and(imageFrame, imageFrame, mask=x_color_mask)

    # Creating contour to track x color
    contours, hierarchy = cv2.findContours(x_color_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    piece_count = 0
    for pic, contour in enumerate(contours):
        area = cv2.contourArea(contour)
        if (area > 300):
            piece_count += 1
            x, y, w, h = cv2.boundingRect(contour)
            imageFrame = cv2.rectangle(imageFrame, (x, y),
                                        (x + w, y + h),
                                        (0, 0, 255), 10)

   
    timestamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    output_filename = f"output-{timestamp}.jpg"
    os.makedirs("./output", exist_ok=True)
    output_path = os.path.join("./output", output_filename)
    cv2.imwrite(output_path, imageFrame)

    result = {
        "output_image": output_path,
        "pieces_detected": f"{piece_count}",
        "color_analyzed": f"{hex_color}"
    }
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze image fragments by color")
    parser.add_argument("--image_source", required=True, help="Path to the image file")
    parser.add_argument("--hex_color", required=True, help="Hex color code (e.g. #A98876)")
    parser.add_argument("--delta_h", required=True, help="Delta H value (e.g. 30)")
    parser.add_argument("--delta_s", required=True, help="Delta S value (e.g. 30)")
    parser.add_argument("--delta_v", required=True, help="Delta V value (e.g. 10)")

    args = parser.parse_args()

    result = None
#    result = processImage(args.image_source, args.hex_color,int(args.delta_h), int(args.delta_s), int(args.delta_v))
    result = processImage(args.image_source, args.hex_color)
    print(json.dumps(result))