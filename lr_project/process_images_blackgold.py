#!/usr/bin/env python3
"""
Ultra-Consistent Black-Gold Image Processor
Processes all LR presentation images with identical design elements
"""

from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math
import os
import sys

def create_glow_layer(size, frame_rect, blur_radius, opacity):
    """Create a single glow layer"""
    glow = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(glow)
    
    # Draw golden rectangle for glow - MUCH BRIGHTER!
    gold_color = (255, 215, 100, int(255 * opacity))  # Brighter gold
    draw.rectangle(frame_rect, fill=gold_color, outline=gold_color, width=50)
    
    # Apply blur
    glow = glow.filter(ImageFilter.GaussianBlur(blur_radius))
    return glow

def draw_hexagon(draw, center_x, center_y, size, rotation=0):
    """Draw a hexagon outline"""
    points = []
    for i in range(6):
        angle = math.radians(60 * i + rotation)
        x = center_x + size * math.cos(angle)
        y = center_y + size * math.sin(angle)
        points.append((x, y))
    
    # Golden outline
    draw.polygon(points, outline=(201, 169, 97, 150), width=2)

def draw_star(draw, center_x, center_y, size):
    """Draw a 4-pointed star (diamond shape)"""
    points = [
        (center_x, center_y - size),  # top
        (center_x + size, center_y),  # right
        (center_x, center_y + size),  # bottom
        (center_x - size, center_y),  # left
    ]
    draw.polygon(points, fill=(244, 228, 166, 255))  # #F4E4A6

def draw_glass_rectangle(draw, x, y, width, height, rotation):
    """Draw a glass-like rectangle"""
    # Create a temporary image for the rotated rectangle
    temp = Image.new('RGBA', (int(width*2), int(height*2)), (0, 0, 0, 0))
    temp_draw = ImageDraw.Draw(temp)
    
    # Draw rectangle with rounded corners
    rect_x = width // 2
    rect_y = height // 2
    temp_draw.rounded_rectangle(
        [(rect_x-width//2, rect_y-height//2), (rect_x+width//2, rect_y+height//2)],
        radius=10,
        fill=(255, 255, 255, 15),  # Very transparent fill
        outline=(255, 255, 255, 60),  # Semi-transparent border
        width=2
    )
    
    # Rotate
    temp = temp.rotate(rotation, expand=True)
    return temp

def process_image(input_path, output_path, reference_w=1184, reference_h=864):
    """
    Process a single image with black-gold design
    
    Args:
        input_path: Path to original image
        output_path: Path to save processed image
        reference_w, reference_h: Reference dimensions for proportional scaling
    """
    print(f"Processing: {os.path.basename(input_path)}")
    
    # Load original image
    try:
        original = Image.open(input_path).convert('RGBA')
    except Exception as e:
        print(f"  ERROR: Could not load image: {e}")
        return False
    
    width, height = original.size
    print(f"  Dimensions: {width}x{height}")
    
    # Create black background
    result = Image.new('RGBA', (width, height), (0, 0, 0, 255))
    
    # Calculate frame position (92-95% of image size)
    frame_scale = 0.935  # 93.5% for good balance
    frame_margin = int((1 - frame_scale) * width / 2)
    frame_rect = [
        frame_margin,
        int(frame_margin * height / width),
        width - frame_margin,
        height - int(frame_margin * height / width)
    ]
    
    # === STEP 1: Add massive glow effect (3 layers) ===
    print("  Adding glow layers...")
    glow1 = create_glow_layer((width, height), frame_rect, 80, 1.0)
    glow2 = create_glow_layer((width, height), frame_rect, 150, 0.9)
    glow3 = create_glow_layer((width, height), frame_rect, 250, 0.8)
    
    result = Image.alpha_composite(result, glow3)
    result = Image.alpha_composite(result, glow2)
    result = Image.alpha_composite(result, glow1)
    
    # === STEP 2: Add gold shimmer at top ===
    print("  Adding gold shimmer...")
    shimmer = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    shimmer_draw = ImageDraw.Draw(shimmer)
    shimmer_width = int(width * 0.4)
    shimmer_height = int(height * 0.15)
    shimmer_x = width // 2
    shimmer_y = int(height * 0.05)
    
    # Draw soft ellipse for shimmer - MUCH BRIGHTER!
    shimmer_draw.ellipse(
        [shimmer_x - shimmer_width//2, shimmer_y,
         shimmer_x + shimmer_width//2, shimmer_y + shimmer_height],
        fill=(255, 235, 150, 200)  # Brighter gold with more opacity
    )
    shimmer = shimmer.filter(ImageFilter.GaussianBlur(80))
    result = Image.alpha_composite(result, shimmer)
    
    # === STEP 3: Add glass rectangles (4 pieces) ===
    print("  Adding glass elements...")
    # Calculate proportional positions
    scale_x = width / reference_w
    scale_y = height / reference_h
    
    glass_positions = [
        (int(200 * scale_x), int(150 * scale_y), 80, 120, 15),   # top-left
        (int(900 * scale_x), int(180 * scale_y), 120, 180, -20), # top-right
        (int(150 * scale_x), int(550 * scale_y), 150, 220, -10), # bottom-left
        (int(850 * scale_x), int(600 * scale_y), 120, 180, 12),  # bottom-right
    ]
    
    for x, y, w, h, rot in glass_positions:
        glass = draw_glass_rectangle(None, x, y, int(w * scale_x), int(h * scale_y), rot)
        result.paste(glass, (int(x - glass.width//2), int(y - glass.height//2)), glass)
    
    # === STEP 4: Add hexagons (5 pieces) ===
    print("  Adding hexagons...")
    draw = ImageDraw.Draw(result)
    
    hexagon_positions = [
        (int(80 * scale_x), int(100 * scale_y), 20, 0),
        (int(1050 * scale_x), int(150 * scale_y), 30, 20),
        (int(100 * scale_x), int(650 * scale_y), 20, 15),
        (int(1000 * scale_x), int(400 * scale_y), 20, -10),
        (int(1080 * scale_x), int(720 * scale_y), 30, 25),
    ]
    
    for x, y, size, rot in hexagon_positions:
        draw_hexagon(draw, x, y, int(size * min(scale_x, scale_y)), rot)
    
    # === STEP 5: Add stars (6 pieces) ===
    print("  Adding stars...")
    star_positions = [
        (int(120 * scale_x), int(350 * scale_y), 4),
        (int(1020 * scale_x), int(540 * scale_y), 6),
        (int(180 * scale_x), int(740 * scale_y), 4),
        (int(900 * scale_x), int(200 * scale_y), 4),
        (int(560 * scale_x), int(160 * scale_y), 4),
        (int(420 * scale_x), int(780 * scale_y), 4),
    ]
    
    for x, y, size in star_positions:
        # Add glow for each star
        star_glow = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        star_draw = ImageDraw.Draw(star_glow)
        star_draw.ellipse([x-15, y-15, x+15, y+15], fill=(244, 228, 166, 100))
        star_glow = star_glow.filter(ImageFilter.GaussianBlur(20))
        result = Image.alpha_composite(result, star_glow)
        
        # Draw star
        draw_star(draw, x, y, int(size * min(scale_x, scale_y)))
    
    # === STEP 6: Paste original image (centered) ===
    print("  Pasting original content...")
    result.paste(original, (0, 0), original)
    
    # === STEP 7: Add golden frame ===
    print("  Adding golden frame...")
    draw = ImageDraw.Draw(result)
    
    # Draw frame with gradient effect (simulate with multiple lines)
    frame_thickness = max(5, int(7 * min(scale_x, scale_y)))
    for i in range(frame_thickness):
        # Gradient from light to dark gold
        progress = i / frame_thickness
        r = int(233 + (155 - 233) * progress)  # #E9D78E to #9B7E3C
        g = int(215 + (126 - 215) * progress)
        b = int(142 + (60 - 142) * progress)
        
        draw.rectangle(
            [frame_rect[0] + i, frame_rect[1] + i,
             frame_rect[2] - i, frame_rect[3] - i],
            outline=(r, g, b, 255),
            width=1
        )
    
    # === STEP 8: Add reflection (for products) ===
    # Check if this looks like a product image (has transparency or white background)
    if 'product' in input_path.lower() or 'aloe' in input_path.lower() or \
       'zeitgard' in input_path.lower() or 'katalog' in input_path.lower():
        print("  Adding product reflection...")
        reflection = original.copy()
        reflection = reflection.transpose(Image.FLIP_TOP_BOTTOM)
        
        # Create fade mask
        fade = Image.new('L', (width, height), 0)
        fade_draw = ImageDraw.Draw(fade)
        fade_height = int(height * 0.3)
        for y in range(fade_height):
            alpha = int(30 * (1 - y / fade_height))
            fade_draw.rectangle([0, height - fade_height + y, width, height - fade_height + y + 1],
                              fill=alpha)
        
        reflection.putalpha(fade)
        result = Image.alpha_composite(result, reflection)
    
    # === STEP 9: Save result ===
    print(f"  Saving to: {output_path}")
    result = result.convert('RGB')  # Convert to RGB for PNG
    result.save(output_path, 'PNG', optimize=True)
    print(f"  ✓ Success!")
    
    return True

def main():
    if len(sys.argv) < 3:
        print("Usage: python3 process_images_blackgold.py <input_image> <output_image>")
        print("   or: python3 process_images_blackgold.py <input_dir> <output_dir>")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    
    if os.path.isfile(input_path):
        # Process single file
        process_image(input_path, output_path)
    elif os.path.isdir(input_path):
        # Process directory
        os.makedirs(output_path, exist_ok=True)
        for filename in os.listdir(input_path):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                input_file = os.path.join(input_path, filename)
                output_file = os.path.join(output_path, filename.replace('.jpg', '.png').replace('.jpeg', '.png'))
                process_image(input_file, output_file)
    else:
        print(f"ERROR: Input path not found: {input_path}")
        sys.exit(1)

if __name__ == '__main__':
    main()

