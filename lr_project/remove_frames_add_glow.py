#!/usr/bin/env python3
"""
Remove frames from images and add rounded corners with white glow
"""

from PIL import Image, ImageDraw, ImageFilter
import os
import glob

def add_rounded_corners_and_glow(input_path, output_path, corner_radius=30, glow_size=40):
    """
    Add rounded corners and white glow to image
    """
    # Open image
    img = Image.open(input_path).convert('RGBA')
    width, height = img.size
    
    # Create mask for rounded corners
    mask = Image.new('L', (width, height), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([(0, 0), (width, height)], corner_radius, fill=255)
    
    # Apply mask to image
    img.putalpha(mask)
    
    # Create white glow background
    glow_img = Image.new('RGBA', (width + glow_size*2, height + glow_size*2), (0, 0, 0, 0))
    
    # Create white glow
    glow_mask = Image.new('L', (width + glow_size*2, height + glow_size*2), 0)
    glow_draw = ImageDraw.Draw(glow_mask)
    glow_draw.rounded_rectangle(
        [(glow_size//2, glow_size//2), (width + glow_size*3//2, height + glow_size*3//2)], 
        corner_radius + glow_size//2, 
        fill=255
    )
    
    # Apply blur for glow effect
    glow_mask = glow_mask.filter(ImageFilter.GaussianBlur(glow_size//2))
    
    # Create white glow layer
    white_glow = Image.new('RGBA', glow_img.size, (255, 255, 255, 0))
    white_glow.putalpha(glow_mask)
    
    # Composite: glow background + original image
    glow_img = Image.alpha_composite(glow_img, white_glow)
    glow_img.paste(img, (glow_size, glow_size), img)
    
    # Save
    glow_img.save(output_path, 'PNG')
    print(f"✅ Processed: {os.path.basename(input_path)}")

def main():
    input_dir = '/home/ubuntu/BILDER_FINAL_CLEAN_ELEGANT'
    output_dir = '/home/ubuntu/BILDER_NO_FRAMES'
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Get all PNG files
    image_files = glob.glob(f'{input_dir}/*.png')
    
    print(f"🚀 Processing {len(image_files)} images...")
    
    for i, input_path in enumerate(image_files, 1):
        filename = os.path.basename(input_path)
        output_path = os.path.join(output_dir, filename)
        
        try:
            add_rounded_corners_and_glow(input_path, output_path)
            print(f"   Progress: {i}/{len(image_files)}")
        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")
    
    print(f"\n🎉 DONE! All images processed!")
    print(f"📁 Output: {output_dir}")

if __name__ == '__main__':
    main()

