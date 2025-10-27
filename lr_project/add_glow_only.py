#!/usr/bin/env python3
"""
Add white glow to images without any frames - floating effect
"""

from PIL import Image, ImageDraw, ImageFilter
import os
import glob

def add_white_glow_floating(input_path, output_path, glow_size=60, corner_radius=20):
    """
    Add white glow to image for floating effect - NO frames
    """
    # Open image
    img = Image.open(input_path).convert('RGBA')
    width, height = img.size
    
    # Create output image with extra space for glow
    output_width = width + glow_size * 2
    output_height = height + glow_size * 2
    output_img = Image.new('RGBA', (output_width, output_height), (0, 0, 0, 0))
    
    # Create white glow mask
    glow_mask = Image.new('L', (output_width, output_height), 0)
    glow_draw = ImageDraw.Draw(glow_mask)
    
    # Draw rounded rectangle for glow
    glow_draw.rounded_rectangle(
        [(glow_size//2, glow_size//2), (output_width - glow_size//2, output_height - glow_size//2)],
        corner_radius + glow_size//3,
        fill=255
    )
    
    # Apply strong blur for glow effect
    glow_mask = glow_mask.filter(ImageFilter.GaussianBlur(glow_size//1.5))
    
    # Create white glow layer
    white_glow = Image.new('RGBA', (output_width, output_height), (255, 255, 255, 0))
    white_glow.putalpha(glow_mask)
    
    # Composite: white glow + original image
    output_img = Image.alpha_composite(output_img, white_glow)
    
    # Add rounded corners to original image
    mask = Image.new('L', (width, height), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([(0, 0), (width, height)], corner_radius, fill=255)
    img.putalpha(mask)
    
    # Paste original image on top
    output_img.paste(img, (glow_size, glow_size), img)
    
    # Save
    output_img.save(output_path, 'PNG')
    print(f"✅ Processed: {os.path.basename(input_path)}")

def is_circular_logo(filename):
    """Check if file is a circular logo that should not be processed"""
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
    output_dir = '/home/ubuntu/BILDER_FLOATING_GLOW'
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Get all PNG files
    image_files = glob.glob(f'{input_dir}/*.png')
    
    print(f"🚀 Processing {len(image_files)} images...")
    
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
            add_white_glow_floating(input_path, output_path)
            processed += 1
        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")
    
    print(f"\n🎉 DONE!")
    print(f"   ✅ Processed: {processed} images")
    print(f"   ⭕ Skipped (circular): {skipped} images")
    print(f"📁 Output: {output_dir}")

if __name__ == '__main__':
    main()

