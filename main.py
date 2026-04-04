from refraction import calculate_ray_crossed_monitor_coord
from PIL import Image
import numpy as np
import math
import sys


if __name__ == '__main__':
    if len(sys.argv) != 2 and len(sys.argv) != 3:
        print("python main.py <input_path> <output_path>")
        exit()
    # Define position of orb and screen (All measured in cm)
    origin = (300, 270, 0)
    orb_center = (300, 270, 200)
    orb_radius = 30
    screen_top_left = (0, 440, 450)
    screen_bottom_right = (600, 100, 450)
    screen_resolution = (1920, 1080)

    # Load image into np
    image_path = sys.argv[1]
    image_arr = np.array(Image.open(image_path))  # first index is height, second is width
    h, w, _ = image_arr.shape
    projected_image = np.zeros((1080, 1920, 4))

    proj_length = (orb_radius * 2) * 0.65
    c = proj_length / w
    w_proj = c * w
    h_proj = c * h
    screen_width = screen_bottom_right[0] - screen_top_left[0]
    screen_height = screen_top_left[1] - screen_bottom_right[1]
    print("_"*100)
    for y in range(h):
        if (y % int(h / 100)) == 0: print("#", end="", flush=True)
        for x in range(w):
            pixel_origin = (origin[0] + (x * c) - (w_proj / 2), origin[1] + (y * c) - (h_proj / 2),  origin[2])
            xr = orb_radius * (math.sqrt(1 - (((x * c) - (w_proj / 2))/orb_radius) ** 2))
            yr = orb_radius * (math.sqrt(1 - (((y * c) - (h_proj / 2))/orb_radius) ** 2))
            _, _, new_x = calculate_ray_crossed_monitor_coord((pixel_origin[2], pixel_origin[0]), (orb_center[2], orb_center[0]), yr, 0, screen_top_left[2])
            _, _, new_y = calculate_ray_crossed_monitor_coord((pixel_origin[2], pixel_origin[1]), (orb_center[2], orb_center[1]), xr, 0, screen_top_left[2])
            pixel_x = int((new_x[1] / screen_width) * screen_resolution[0])
            pixel_y = int(((new_y[1] - 100) / screen_height) * screen_resolution[1])
            # projected_image[pixel_y][pixel_x] = image_arr[h-y-1][w-x-1]
            projected_image[pixel_y][pixel_x] = image_arr[y][x]
    
    image = Image.fromarray(np.uint8(projected_image)).convert('RGBA')

    output_path = 'output.png'
    if len(sys.argv) == 3: output_path = sys.argv[2]
    image.save(output_path)