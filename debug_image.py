"""
Run this script to see the exact color values of your image.
Usage: python debug_image.py <path_to_image>
"""
import sys
import numpy as np
from PIL import Image

def analyze(path):
    img = Image.open(path).convert("RGB")
    img_small = img.resize((128, 128))
    arr = np.array(img_small, dtype=np.float32)

    r, g, b = arr[:,:,0], arr[:,:,1], arr[:,:,2]
    mean_r = float(np.mean(r))
    mean_g = float(np.mean(g))
    mean_b = float(np.mean(b))
    brightness = (mean_r + mean_g + mean_b) / 3.0
    std_brightness = float(np.std((r + g + b) / 3.0))
    r_b_gap = mean_r - mean_b

    arr_hsv = np.array(img_small.convert("HSV"), dtype=np.float32)
    mean_sat = float(np.mean(arr_hsv[:,:,1]))
    mean_hue = float(np.mean(arr_hsv[:,:,0]))

    print(f"mean_r:      {mean_r:.1f}")
    print(f"mean_g:      {mean_g:.1f}")
    print(f"mean_b:      {mean_b:.1f}")
    print(f"brightness:  {brightness:.1f}")
    print(f"std_bright:  {std_brightness:.1f}")
    print(f"r_b_gap:     {r_b_gap:.1f}")
    print(f"mean_sat:    {mean_sat:.1f}")
    print(f"mean_hue:    {mean_hue:.1f}")
    print(f"yellow_ratio:{(mean_r+mean_g)/(mean_b+1e-5):.2f}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python debug_image.py <image_path>")
    else:
        analyze(sys.argv[1])
