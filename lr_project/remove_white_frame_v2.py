#!/usr/bin/env python3
"""
Remove white frame/border from images by cropping a fixed border.
"""

from PIL import Image
import os

def remove_white_frame_fixed(input_path, output_path, border_size=60):
    """
    Remove the white frame by cropping a fixed border size.
    """
    print(f"Processing: {input_path}")
    
    # Open image
    img = Image.open(input_path).convert("RGBA")
    width, height = img.size
    
    print(f"  Original size: {width}x{height}")
    print(f"  Cropping {border_size}px border on all sides...")
    
    # Crop border
    cropped = img.crop((border_size, border_size, width - border_size, height - border_size))
    
    print(f"  New size: {cropped.size[0]}x{cropped.size[1]}")
    
    # Save
    cropped.save(output_path, "PNG", optimize=True)
    print(f"  ✅ Saved: {output_path}")
    
    return cropped

# Process the LR building image
input_file = "/home/ubuntu/upload/pasted_file_zidLTM_image.png"
output_file = "/home/ubuntu/LR-Projekt/assets/images/lr_gebaeude_no_frame.png"

print("🚀 Removing white frame from LR building image...")
print("Testing different border sizes...\n")

# Try different border sizes
for border in [40, 50, 60, 70]:
    test_output = f"/home/ubuntu/test_border_{border}.png"
    remove_white_frame_fixed(input_file, test_output, border_size=border)
    print()

print("🎉 DONE! Check the test images to see which border size is best!")
print("Files created:")
for border in [40, 50, 60, 70]:
    print(f"  - /home/ubuntu/test_border_{border}.png")

