#!/usr/bin/env python3
"""
Premium Black-Gold Image Processor v3 FINAL
Based on perfect reference images from external AI
Processes all 56 images with consistent design
"""

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import os
import math

def create_hexagon_points(center_x, center_y, size):
    """Create hexagon polygon points"""
    points = []
    for i in range(6):
        angle = math.radians(60 * i)
        x = center_x + size * math.cos(angle)
        y = center_y + size * math.sin(angle)
        points.append((x, y))
    return points

def create_star_points(center_x, center_y, size):
    """Create 4-pointed star (diamond) points"""
    return [
        (center_x, center_y - size),  # Top
        (center_x + size, center_y),  # Right
        (center_x, center_y + size),  # Bottom
        (center_x - size, center_y)   # Left
    ]

def add_premium_effects(img_path, output_path):
    """
    Add premium black-gold design to image
    Based on perfect reference images
    """
    
    # Open original image
    original = Image.open(img_path).convert('RGBA')
    width, height = original.size
    
    print(f"Processing: {os.path.basename(img_path)} ({width}x{height})")
    
    # Create black background canvas (same size as original!)
    canvas = Image.new('RGBA', (width, height), (0, 0, 0, 255))
    
    # Calculate proportional sizes
    scale_factor = min(width, height) / 1000  # Base scale
    
    # === STEP 1: MASSIVE GLOW EFFECT (3 LAYERS) ===
    
    # Calculate frame position (92-95% of image size)
    frame_margin = int(width * 0.05)  # 5% margin
    frame_width = width - (frame_margin * 2)
    frame_height = height - (frame_margin * 2)
    
    # Create glow layers
    glow_layers = []
    
    # Layer 1: Inner glow (brightest)
    glow1 = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw1 = ImageDraw.Draw(glow1)
    draw1.rectangle(
        [frame_margin, frame_margin, frame_margin + frame_width, frame_margin + frame_height],
        fill=(233, 215, 142, 255),  # Bright gold, full opacity
        outline=None
    )
    glow1 = glow1.filter(ImageFilter.GaussianBlur(int(100 * scale_factor)))
    glow_layers.append(glow1)
    
    # Layer 2: Middle glow
    glow2 = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw2 = ImageDraw.Draw(glow2)
    draw2.rectangle(
        [frame_margin, frame_margin, frame_margin + frame_width, frame_margin + frame_height],
        fill=(201, 169, 97, 200),  # Medium gold, 80% opacity
        outline=None
    )
    glow2 = glow2.filter(ImageFilter.GaussianBlur(int(200 * scale_factor)))
    glow_layers.append(glow2)
    
    # Layer 3: Outer glow (softest)
    glow3 = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw3 = ImageDraw.Draw(glow3)
    draw3.rectangle(
        [frame_margin, frame_margin, frame_margin + frame_width, frame_margin + frame_height],
        fill=(155, 126, 60, 128),  # Dark gold, 50% opacity
        outline=None
    )
    glow3 = glow3.filter(ImageFilter.GaussianBlur(int(300 * scale_factor)))
    glow_layers.append(glow3)
    
    # Composite all glow layers onto canvas
    for glow in glow_layers:
        canvas = Image.alpha_composite(canvas, glow)
    
    # === STEP 2: GOLD SHIMMER TOP ===
    shimmer = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw_shimmer = ImageDraw.Draw(shimmer)
    
    # Create radial gradient effect (ellipse)
    shimmer_width = int(width * 0.4)
    shimmer_height = int(height * 0.3)
    shimmer_x = width // 2
    shimmer_y = int(height * 0.15)
    
    # Draw multiple ellipses for gradient effect
    for i in range(20, 0, -1):
        opacity = int(38 * (i / 20))  # Max 15% opacity
        size_mult = i / 20
        draw_shimmer.ellipse(
            [
                shimmer_x - int(shimmer_width * size_mult),
                shimmer_y - int(shimmer_height * size_mult),
                shimmer_x + int(shimmer_width * size_mult),
                shimmer_y + int(shimmer_height * size_mult)
            ],
            fill=(233, 215, 142, opacity)
        )
    
    shimmer = shimmer.filter(ImageFilter.GaussianBlur(int(50 * scale_factor)))
    canvas = Image.alpha_composite(canvas, shimmer)
    
    # === STEP 3: GLASS ELEMENTS (4 pieces) ===
    glass_layer = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw_glass = ImageDraw.Draw(glass_layer)
    
    glass_size_w = int(120 * scale_factor)
    glass_size_h = int(80 * scale_factor)
    
    glass_positions = [
        (int(width * 0.08), int(height * 0.12), -15),   # Top left
        (int(width * 0.75), int(height * 0.08), 20),    # Top right
        (int(width * 0.12), int(height * 0.70), 10),    # Bottom left
        (int(width * 0.80), int(height * 0.75), -12)    # Bottom right
    ]
    
    for x, y, rotation in glass_positions:
        # Create glass rectangle
        glass_elem = Image.new('RGBA', (glass_size_w, glass_size_h), (0, 0, 0, 0))
        draw_elem = ImageDraw.Draw(glass_elem)
        
        # Fill with semi-transparent white
        draw_elem.rounded_rectangle(
            [0, 0, glass_size_w, glass_size_h],
            radius=8,
            fill=(255, 255, 255, 20),  # 8% opacity
            outline=(255, 255, 255, 38),  # 15% opacity
            width=2
        )
        
        # Rotate
        glass_elem = glass_elem.rotate(rotation, expand=True)
        
        # Paste onto glass layer
        glass_layer.paste(glass_elem, (x, y), glass_elem)
    
    glass_layer = glass_layer.filter(ImageFilter.GaussianBlur(int(10 * scale_factor)))
    canvas = Image.alpha_composite(canvas, glass_layer)
    
    # === STEP 4: HEXAGONS (5 pieces) ===
    hex_layer = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw_hex = ImageDraw.Draw(hex_layer)
    
    hex_size = int(20 * scale_factor)
    
    hex_positions = [
        (int(width * 0.15), int(height * 0.18)),  # Top left
        (int(width * 0.82), int(height * 0.15)),  # Top right
        (int(width * 0.50), int(height * 0.50)),  # Center
        (int(width * 0.18), int(height * 0.78)),  # Bottom left
        (int(width * 0.85), int(height * 0.82))   # Bottom right
    ]
    
    for x, y in hex_positions:
        points = create_hexagon_points(x, y, hex_size)
        draw_hex.polygon(points, fill=(155, 126, 60, 26), outline=(233, 215, 142, 64), width=2)
    
    canvas = Image.alpha_composite(canvas, hex_layer)
    
    # === STEP 5: STARS (6 pieces) ===
    star_layer = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw_star = ImageDraw.Draw(star_layer)
    
    star_size = int(8 * scale_factor)
    
    star_positions = [
        (int(width * 0.10), int(height * 0.25)),
        (int(width * 0.88), int(height * 0.22)),
        (int(width * 0.25), int(height * 0.45)),
        (int(width * 0.75), int(height * 0.55)),
        (int(width * 0.20), int(height * 0.85)),
        (int(width * 0.90), int(height * 0.88))
    ]
    
    for x, y in star_positions:
        points = create_star_points(x, y, star_size)
        draw_star.polygon(points, fill=(233, 215, 142, 230))
    
    # Add glow to stars
    star_layer = star_layer.filter(ImageFilter.GaussianBlur(int(20 * scale_factor)))
    canvas = Image.alpha_composite(canvas, star_layer)
    
    # === STEP 6: PLACE ORIGINAL IMAGE ===
    # Center the original image on canvas
    canvas.paste(original, (0, 0), original)
    
    # === STEP 7: GOLDEN FRAME ===
    frame_layer = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw_frame = ImageDraw.Draw(frame_layer)
    
    frame_thickness = max(5, int(6 * scale_factor))
    
    # Draw golden frame (gradient effect with multiple lines)
    colors = [
        (155, 126, 60),   # Dark gold
        (201, 169, 97),   # Medium gold
        (233, 215, 142),  # Bright gold
        (201, 169, 97),   # Medium gold
        (155, 126, 60)    # Dark gold
    ]
    
    for i, color in enumerate(colors):
        offset = i
        draw_frame.rounded_rectangle(
            [
                frame_margin + offset,
                frame_margin + offset,
                frame_margin + frame_width - offset,
                frame_margin + frame_height - offset
            ],
            radius=8,
            outline=color + (255,),
            width=1
        )
    
    canvas = Image.alpha_composite(canvas, frame_layer)
    
    # === STEP 8: REFLECTION (only for products) ===
    # Check if image likely contains product (heuristic: aspect ratio)
    aspect_ratio = width / height
    is_product = 1.0 < aspect_ratio < 1.6  # Typical product images
    
    if is_product:
        # Create reflection
        reflection = original.copy()
        reflection = reflection.transpose(Image.FLIP_TOP_BOTTOM)
        
        # Fade out reflection
        alpha = reflection.split()[3] if reflection.mode == 'RGBA' else Image.new('L', reflection.size, 255)
        gradient = Image.new('L', reflection.size, 0)
        draw_grad = ImageDraw.Draw(gradient)
        
        for y in range(height):
            opacity = int(100 * (1 - y / height))  # Fade from 40% to 0%
            draw_grad.rectangle([0, y, width, y + 1], fill=opacity)
        
        alpha = ImageEnhance.Brightness(alpha).enhance(0.4)
        reflection.putalpha(alpha)
        
        # Paste reflection at bottom
        reflection_height = int(height * 0.2)
        reflection_cropped = reflection.crop((0, 0, width, reflection_height))
        canvas.paste(reflection_cropped, (0, height - reflection_height), reflection_cropped)
    
    # === STEP 9: SAVE ===
    # Convert to RGB for final output
    final = Image.new('RGB', (width, height), (0, 0, 0))
    final.paste(canvas, (0, 0), canvas)
    
    final.save(output_path, 'PNG', quality=100)
    print(f"✅ Saved: {output_path}")

def process_all_images():
    """Process all 56 images"""
    
    # Input/Output directories
    input_dir = '/home/ubuntu/LR-Projekt/assets/images'
    output_dir = '/home/ubuntu/LR-Projekt-PROCESSED'
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Get all images
    image_files = []
    for file in os.listdir(input_dir):
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            # Skip logos
            if 'logo' not in file.lower() and 'team' not in file.lower():
                image_files.append(file)
    
    print(f"\n🎨 Found {len(image_files)} images to process\n")
    
    # Process each image
    for i, filename in enumerate(image_files, 1):
        input_path = os.path.join(input_dir, filename)
        output_filename = os.path.splitext(filename)[0] + '_processed.png'
        output_path = os.path.join(output_dir, output_filename)
        
        print(f"[{i}/{len(image_files)}] Processing: {filename}")
        
        try:
            add_premium_effects(input_path, output_path)
        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")
            continue
    
    print(f"\n✅ DONE! Processed {len(image_files)} images")
    print(f"📁 Output directory: {output_dir}")

if __name__ == '__main__':
    process_all_images()

