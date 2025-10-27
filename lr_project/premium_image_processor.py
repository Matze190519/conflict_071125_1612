#!/usr/bin/env python3
"""
Premium Black & Gold Image Processor
High-end luxury design with sophisticated effects
"""

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
import numpy as np
import random
import math
import os

class PremiumImageProcessor:
    def __init__(self):
        self.gold_color = (255, 215, 0)  # #FFD700
        self.black_bg = (0, 0, 0)
        
    def create_radial_gradient(self, size, center_color, edge_color):
        """Create a radial gradient for premium background"""
        width, height = size
        gradient = Image.new('RGB', size, edge_color)
        draw = ImageDraw.Draw(gradient, 'RGBA')
        
        center_x, center_y = width // 2, height // 2
        max_radius = math.sqrt(center_x**2 + center_y**2)
        
        for radius in range(int(max_radius), 0, -5):
            alpha = int(255 * (radius / max_radius) * 0.3)
            color = center_color + (alpha,)
            draw.ellipse(
                [center_x - radius, center_y - radius,
                 center_x + radius, center_y + radius],
                fill=color
            )
        
        return gradient
    
    def add_bokeh_lights(self, image, count=8):
        """Add subtle bokeh light effects"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            x = random.randint(int(width * 0.1), int(width * 0.9))
            y = random.randint(int(height * 0.1), int(height * 0.9))
            radius = random.randint(20, 60)
            
            # Gold bokeh with transparency
            alpha = random.randint(10, 30)
            color = self.gold_color + (alpha,)
            
            # Draw soft circle
            for r in range(radius, 0, -2):
                current_alpha = int(alpha * (r / radius))
                draw.ellipse(
                    [x - r, y - r, x + r, y + r],
                    fill=self.gold_color + (current_alpha,)
                )
        
        return Image.alpha_composite(image.convert('RGBA'), overlay)
    
    def add_hexagons(self, image, count=5):
        """Add subtle hexagonal decorative elements"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            x = random.randint(int(width * 0.05), int(width * 0.95))
            y = random.randint(int(height * 0.05), int(height * 0.95))
            size = random.randint(30, 80)
            
            # Create hexagon points
            points = []
            for i in range(6):
                angle = math.radians(60 * i)
                px = x + size * math.cos(angle)
                py = y + size * math.sin(angle)
                points.append((px, py))
            
            # Draw hexagon outline with transparency
            alpha = random.randint(15, 40)
            draw.polygon(points, outline=self.gold_color + (alpha,), width=2)
        
        return Image.alpha_composite(image.convert('RGBA'), overlay)
    
    def add_stars(self, image, count=4):
        """Add subtle star decorations"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            x = random.randint(int(width * 0.1), int(width * 0.9))
            y = random.randint(int(height * 0.1), int(height * 0.9))
            size = random.randint(8, 20)
            
            alpha = random.randint(40, 80)
            color = self.gold_color + (alpha,)
            
            # Draw 4-point star
            draw.line([x, y - size, x, y + size], fill=color, width=2)
            draw.line([x - size, y, x + size, y], fill=color, width=2)
            
            # Add diagonal lines for 8-point star
            half = int(size * 0.7)
            draw.line([x - half, y - half, x + half, y + half], fill=color, width=1)
            draw.line([x - half, y + half, x + half, y - half], fill=color, width=1)
        
        return Image.alpha_composite(image.convert('RGBA'), overlay)
    
    def add_glow_effect(self, image, glow_radius=20):
        """Add subtle glow around non-black areas"""
        # Convert to RGBA
        img_rgba = image.convert('RGBA')
        
        # Create mask from alpha channel or from non-black pixels
        if img_rgba.mode == 'RGBA':
            mask = img_rgba.split()[3]
        else:
            # Create mask from non-black pixels
            gray = img_rgba.convert('L')
            mask = gray.point(lambda x: 255 if x > 10 else 0)
        
        # Create glow
        glow = mask.filter(ImageFilter.GaussianBlur(glow_radius))
        
        # Colorize glow to gold
        glow_colored = Image.new('RGBA', image.size, (0, 0, 0, 0))
        glow_array = np.array(glow)
        glow_colored_array = np.zeros((image.size[1], image.size[0], 4), dtype=np.uint8)
        glow_colored_array[:, :, 0] = self.gold_color[0]
        glow_colored_array[:, :, 1] = self.gold_color[1]
        glow_colored_array[:, :, 2] = self.gold_color[2]
        glow_colored_array[:, :, 3] = (glow_array * 0.3).astype(np.uint8)
        
        glow_colored = Image.fromarray(glow_colored_array, 'RGBA')
        
        return Image.alpha_composite(img_rgba, glow_colored)
    
    def add_glass_elements(self, image, count=3):
        """Add glassmorphism effect elements"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            x = random.randint(int(width * 0.1), int(width * 0.9))
            y = random.randint(int(height * 0.1), int(height * 0.9))
            w = random.randint(80, 150)
            h = random.randint(80, 150)
            
            # Create glass rectangle with border
            alpha = 15
            fill_color = (255, 255, 255, alpha)
            border_color = self.gold_color + (40,)
            
            draw.rectangle([x, y, x + w, y + h], fill=fill_color, outline=border_color, width=2)
        
        # Apply blur for glass effect
        overlay = overlay.filter(ImageFilter.GaussianBlur(5))
        
        return Image.alpha_composite(image.convert('RGBA'), overlay)
    
    def process_image(self, input_path, output_path):
        """Process image with premium black & gold design"""
        print(f"\n{'='*60}")
        print(f"Processing: {os.path.basename(input_path)}")
        print(f"{'='*60}")
        
        # Load original image
        original = Image.open(input_path)
        width, height = original.size
        print(f"Original size: {width}x{height}")
        
        # Create black background with subtle gradient
        background = Image.new('RGB', (width, height), self.black_bg)
        gradient = self.create_radial_gradient(
            (width, height),
            (20, 20, 20),  # Slightly lighter center
            (0, 0, 0)  # Pure black edges
        )
        background = Image.blend(background, gradient, 0.3)
        
        # Convert to RGBA for compositing
        background_rgba = background.convert('RGBA')
        
        # Add bokeh lights (subtle background glow)
        background_rgba = self.add_bokeh_lights(background_rgba, count=6)
        
        # Add glass elements
        background_rgba = self.add_glass_elements(background_rgba, count=3)
        
        # Add hexagons
        background_rgba = self.add_hexagons(background_rgba, count=5)
        
        # Add stars (only 3-4)
        background_rgba = self.add_stars(background_rgba, count=4)
        
        # Composite original image on top
        if original.mode != 'RGBA':
            original = original.convert('RGBA')
        
        # Paste original image
        result = Image.alpha_composite(background_rgba, original)
        
        # Add glow effect around content
        result = self.add_glow_effect(result, glow_radius=15)
        
        # Enhance contrast slightly
        enhancer = ImageEnhance.Contrast(result)
        result = enhancer.enhance(1.1)
        
        # Save result
        result = result.convert('RGB')
        result.save(output_path, 'PNG', quality=95)
        
        print(f"✅ Saved: {output_path}")
        print(f"Final size: {result.size[0]}x{result.size[1]}")
        
        return True


def main():
    """Process all MOODS images"""
    processor = PremiumImageProcessor()
    
    input_dir = "/home/ubuntu/MOODS_TO_PROCESS"
    output_dir = "/home/ubuntu/MOODS_PREMIUM_PROCESSED"
    os.makedirs(output_dir, exist_ok=True)
    
    images = [
        "mood_infusion_women_model.png",
        "mood_infusion_men_model.png",
        "mood_infusion_11_parfums_women.png",
        "mood_infusion_7_parfums_men.png"
    ]
    
    print("\n🎨 PREMIUM IMAGE PROCESSING")
    print(f"Input: {input_dir}")
    print(f"Output: {output_dir}")
    
    success_count = 0
    for img in images:
        input_path = os.path.join(input_dir, img)
        output_path = os.path.join(output_dir, img)
        
        try:
            if processor.process_image(input_path, output_path):
                success_count += 1
        except Exception as e:
            print(f"❌ Error processing {img}: {str(e)}")
    
    print(f"\n{'='*60}")
    print(f"✅ COMPLETED: {success_count}/{len(images)} images processed")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()

