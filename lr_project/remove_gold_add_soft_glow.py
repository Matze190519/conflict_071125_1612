#!/usr/bin/env python3
"""
Remove gold frames from images and add soft white glow (floating effect)
"""

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import os
import glob
import numpy as np

def remove_gold_border(img):
    """
    Remove gold/yellow borders from image by detecting and cropping
    """
    # Convert to numpy array
    img_array = np.array(img.convert('RGB'))
    
    # Detect gold/yellow colors (HSV range for gold)
    # Gold is typically: Hue 40-60, Saturation 40-100, Value 40-100
    from PIL import Image
    import colorsys
    
    # Find non-gold content bounds
    height, width = img_array.shape[:2]
    
    # Simple approach: find the largest rectangular content area
    # by detecting where the image changes from border to content
    
    # For now, just crop a small border if it exists
    border_size = 10
    
    # Check if edges are gold-ish
    top_edge = img_array[0:border_size, :, :]
    bottom_edge = img_array[height-border_size:height, :, :]
    left_edge = img_array[:, 0:border_size, :]
    right_edge = img_array[:, width-border_size:width, :]
    
    # Calculate if edges are gold (high red+green, low blue)
    def is_gold_edge(edge):
        mean_color = edge.mean(axis=(0,1))
        r, g, b = mean_color
        # Gold has high R and G, lower B
        return (r > 100 and g > 80 and b < 150 and abs(r-g) < 50)
    
    crop_top = border_size if is_gold_edge(top_edge) else 0
    crop_bottom = border_size if is_gold_edge(bottom_edge) else 0
    crop_left = border_size if is_gold_edge(left_edge) else 0
    crop_right = border_size if is_gold_edge(right_edge) else 0
    
    # Crop if gold borders detected
    if crop_top or crop_bottom or crop_left or crop_right:
        img = img.crop((crop_left, crop_top, width-crop_right, height-crop_bottom))
    
    return img

def add_soft_white_glow(img, glow_radius=80, corner_radius=20):
    """
    Add soft white glow around image (floating effect like logo)
    """
    # Remove any gold borders first
    img = remove_gold_border(img)
    
    img = img.convert('RGBA')
    width, height = img.size
    
    # Create output with space for glow
    output_width = width + glow_radius * 2
    output_height = height + glow_radius * 2
    output = Image.new('RGBA', (output_width, output_height), (0, 0, 0, 0))
    
    # Create soft white glow
    glow_mask = Image.new('L', (output_width, output_height), 0)
    glow_draw = ImageDraw.Draw(glow_mask)
    
    # Draw multiple layers for soft glow
    for i in range(5):
        alpha = int(255 * (5-i) / 5 * 0.3)  # Decreasing opacity
        offset = glow_radius // 2 + i * 10
        glow_draw.rounded_rectangle(
            [(offset, offset), (output_width - offset, output_height - offset)],
            corner_radius + offset // 2,
            fill=alpha
        )
    
    # Apply strong blur for soft glow
    glow_mask = glow_mask.filter(ImageFilter.GaussianBlur(glow_radius // 2))
    
    # Create white glow layer
    white_glow = Image.new('RGBA', (output_width, output_height), (255, 255, 255, 0))
    white_glow.putalpha(glow_mask)
    
    # Composite glow
    output = Image.alpha_composite(output, white_glow)
    
    # Add rounded corners to original image
    mask = Image.new('L', (width, height), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([(0, 0), (width, height)], corner_radius, fill=255)
    img.putalpha(mask)
    
    # Paste original image on top
    output.paste(img, (glow_radius, glow_radius), img)
    
    return output

def is_circular_logo(filename):
    """Check if file is a circular logo"""
    circular_files = [
        'team_logo.png',
        'lr_40_jahre_logo_transparent.png',
        'kreis_aloe_vera3_20000liter_1500px_sm_small.png',
        'iasc_black.png',
        'dermatest.png',
        'robertet_logo.png',
        'lr_40_jahre_botschafterin.png'
    ]
    return filename in circular_files

def main():
    input_dir = '/home/ubuntu/BILDER_FINAL_CLEAN_ELEGANT'
    output_dir = '/home/ubuntu/BILDER_SOFT_GLOW_FINAL'
    
    os.makedirs(output_dir, exist_ok=True)
    
    image_files = glob.glob(f'{input_dir}/*.png')
    
    print(f"🚀 Processing {len(image_files)} images...")
    print("   Removing gold frames and adding soft white glow...")
    
    processed = 0
    skipped = 0
    
    for input_path in image_files:
        filename = os.path.basename(input_path)
        output_path = os.path.join(output_dir, filename)
        
        # Skip circular logos - copy original
        if is_circular_logo(filename):
            import shutil
            shutil.copy2(input_path, output_path)
            print(f"⭕ Skipped (circular): {filename}")
            skipped += 1
            continue
        
        try:
            img = Image.open(input_path)
            result = add_soft_white_glow(img)
            result.save(output_path, 'PNG')
            print(f"✅ {filename}")
            processed += 1
        except Exception as e:
            print(f"❌ Error: {filename} - {e}")
    
    print(f"\n🎉 DONE!")
    print(f"   ✅ Processed: {processed}")
    print(f"   ⭕ Skipped: {skipped}")
    print(f"📁 Output: {output_dir}")

if __name__ == '__main__':
    main()

