#!/usr/bin/env python3
"""
Remove white frame/border from images while keeping the black background,
stars, glow, and reflection.
"""

from PIL import Image, ImageDraw, ImageFilter
import os

def remove_white_frame(input_path, output_path):
    """
    Remove the white frame from an image by cropping to the inner black area.
    """
    print(f"Processing: {input_path}")
    
    # Open image
    img = Image.open(input_path).convert("RGBA")
    width, height = img.size
    
    # Load pixels
    pixels = img.load()
    
    # Find the white frame boundaries
    # Start from edges and find where white stops
    
    # Find top boundary (where white frame ends)
    top = 0
    for y in range(height):
        # Check middle pixel
        r, g, b, a = pixels[width // 2, y]
        # If pixel is dark (not white), we found the inner area
        if r < 200 and g < 200 and b < 200:
            top = y
            break
    
    # Find bottom boundary
    bottom = height
    for y in range(height - 1, -1, -1):
        r, g, b, a = pixels[width // 2, y]
        if r < 200 and g < 200 and b < 200:
            bottom = y + 1
            break
    
    # Find left boundary
    left = 0
    for x in range(width):
        r, g, b, a = pixels[x, height // 2]
        if r < 200 and g < 200 and b < 200:
            left = x
            break
    
    # Find right boundary
    right = width
    for x in range(width - 1, -1, -1):
        r, g, b, a = pixels[x, height // 2]
        if r < 200 and g < 200 and b < 200:
            right = x + 1
            break
    
    print(f"  Original size: {width}x{height}")
    print(f"  Crop boundaries: left={left}, top={top}, right={right}, bottom={bottom}")
    
    # Crop to remove white frame
    cropped = img.crop((left, top, right, bottom))
    
    print(f"  New size: {cropped.size[0]}x{cropped.size[1]}")
    
    # Save
    cropped.save(output_path, "PNG", optimize=True)
    print(f"  ✅ Saved: {output_path}")
    
    return cropped

# Process the LR building image
input_file = "/home/ubuntu/upload/pasted_file_zidLTM_image.png"
output_file = "/home/ubuntu/LR-Projekt/assets/images/lr_gebaeude_no_frame.png"

print("🚀 Removing white frame from LR building image...")
remove_white_frame(input_file, output_file)
print("\n🎉 DONE!")

