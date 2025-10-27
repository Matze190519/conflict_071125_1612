#!/usr/bin/env python3
"""
Premium Black & Gold Image Processor V2
Replaces background with black, then adds luxury effects
"""

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
import random
import math
import os
import cv2

class PremiumImageProcessorV2:
    def __init__(self):
        self.gold_color = (255, 215, 0)  # #FFD700
        self.black_bg = (0, 0, 0)
        
    def remove_background(self, image):
        """Remove background and make it transparent"""
        # Convert PIL to numpy array
        img_array = np.array(image)
        
        # Convert to HSV for better color detection
        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        
        # Create mask for non-background areas
        # We'll keep darker areas and areas with saturation
        # This preserves people, products, and text
        
        # Create multiple masks
        mask1 = cv2.inRange(hsv[:,:,2], 0, 200)  # Not too bright
        mask2 = cv2.inRange(hsv[:,:,1], 20, 255)  # Has some saturation
        
        # Combine masks
        mask = cv2.bitwise_or(mask1, mask2)
        
        # Invert mask (we want to keep content, remove background)
        mask = cv2.bitwise_not(mask)
        
        # Apply morphological operations to clean up mask
        kernel = np.ones((5,5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        
        # Apply Gaussian blur to soften edges
        mask = cv2.GaussianBlur(mask, (5, 5), 0)
        
        # Create RGBA image
        rgba = cv2.cvtColor(img_array, cv2.COLOR_RGB2RGBA)
        rgba[:, :, 3] = mask
        
        return Image.fromarray(rgba, 'RGBA')
    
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
        """Add subtle glow around content"""
        img_rgba = image.convert('RGBA')
        
        # Get alpha channel as mask
        mask = img_rgba.split()[3]
        
        # Create glow
        glow = mask.filter(ImageFilter.GaussianBlur(glow_radius))
        
        # Colorize glow to gold
        glow_array = np.array(glow)
        glow_colored_array = np.zeros((image.size[1], image.size[0], 4), dtype=np.uint8)
        glow_colored_array[:, :, 0] = self.gold_color[0]
        glow_colored_array[:, :, 1] = self.gold_color[1]
        glow_colored_array[:, :, 2] = self.gold_color[2]
        glow_colored_array[:, :, 3] = (glow_array * 0.3).astype(np.uint8)
        
        glow_colored = Image.fromarray(glow_colored_array)
        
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
        original = Image.open(input_path).convert('RGB')
        width, height = original.size
        print(f"Original size: {width}x{height}")
        
        # Step 1: Remove background
        print("🔍 Removing background...")
        content_with_alpha = self.remove_background(original)
        
        # Step 2: Create black background with subtle gradient
        print("🎨 Creating premium black background...")
        background = Image.new('RGB', (width, height), self.black_bg)
        gradient = self.create_radial_gradient(
            (width, height),
            (20, 20, 20),  # Slightly lighter center
            (0, 0, 0)  # Pure black edges
        )
        background = Image.blend(background, gradient, 0.3)
        background_rgba = background.convert('RGBA')
        
        # Step 3: Add decorative elements to background
        print("✨ Adding decorative elements...")
        background_rgba = self.add_bokeh_lights(background_rgba, count=6)
        background_rgba = self.add_glass_elements(background_rgba, count=3)
        background_rgba = self.add_hexagons(background_rgba, count=5)
        background_rgba = self.add_stars(background_rgba, count=4)
        
        # Step 4: Composite content on background
        print("🖼️  Compositing content...")
        result = Image.alpha_composite(background_rgba, content_with_alpha)
        
        # Step 5: Add glow effect
        print("💫 Adding glow effects...")
        result = self.add_glow_effect(result, glow_radius=15)
        
        # Step 6: Enhance contrast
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
    processor = PremiumImageProcessorV2()
    
    input_dir = "/home/ubuntu/MOODS_TO_PROCESS"
    output_dir = "/home/ubuntu/MOODS_PREMIUM_V2"
    os.makedirs(output_dir, exist_ok=True)
    
    images = [
        "mood_infusion_women_model.png",
        "mood_infusion_men_model.png",
        "mood_infusion_11_parfums_women.png",
        "mood_infusion_7_parfums_men.png"
    ]
    
    print("\n🎨 PREMIUM IMAGE PROCESSING V2")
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
            import traceback
            traceback.print_exc()
    
    print(f"\n{'='*60}")
    print(f"✅ COMPLETED: {success_count}/{len(images)} images processed")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()

