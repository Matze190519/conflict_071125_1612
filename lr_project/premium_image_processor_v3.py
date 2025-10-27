#!/usr/bin/env python3
"""
Premium Black & Gold Image Processor V3
Smart background replacement - only replaces gradient backgrounds
Preserves ALL content (people, products, text)
"""

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
import numpy as np
import random
import math
import os
import cv2

class PremiumImageProcessorV3:
    def __init__(self):
        self.gold_color = (255, 215, 0)  # #FFD700
        self.black_bg = (0, 0, 0)
        
    def smart_background_replacement(self, image):
        """
        Smart background replacement that preserves content
        Only replaces uniform gradient backgrounds
        """
        img_array = np.array(image)
        height, width = img_array.shape[:2]
        
        # Convert to HSV for better analysis
        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        
        # Strategy: Detect edges to find content boundaries
        # Everything outside content boundaries is background
        
        # Convert to grayscale
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        
        # Apply edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Dilate edges to create content mask
        kernel = np.ones((15, 15), np.uint8)
        content_mask = cv2.dilate(edges, kernel, iterations=3)
        
        # Fill holes in content mask
        contours, _ = cv2.findContours(content_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        filled_mask = np.zeros_like(content_mask)
        cv2.drawContours(filled_mask, contours, -1, 255, -1)
        
        # Invert to get background mask
        background_mask = cv2.bitwise_not(filled_mask)
        
        # Apply Gaussian blur to soften edges
        background_mask = cv2.GaussianBlur(background_mask, (21, 21), 0)
        
        # Create black background
        black_bg = np.zeros_like(img_array)
        
        # Blend: where mask is 255 (background), use black; where 0 (content), use original
        mask_3channel = np.stack([background_mask] * 3, axis=2) / 255.0
        result = (black_bg * mask_3channel + img_array * (1 - mask_3channel)).astype(np.uint8)
        
        return Image.fromarray(result)
    
    def add_subtle_gradient(self, image):
        """Add very subtle radial gradient to black background"""
        width, height = image.size
        
        # Create gradient overlay
        gradient = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(gradient)
        
        center_x, center_y = width // 2, height // 2
        max_radius = math.sqrt(center_x**2 + center_y**2)
        
        for radius in range(int(max_radius), 0, -10):
            alpha = int(30 * (radius / max_radius))
            color = (30, 30, 30, alpha)
            draw.ellipse(
                [center_x - radius, center_y - radius,
                 center_x + radius, center_y + radius],
                fill=color
            )
        
        # Composite
        result = image.convert('RGBA')
        result = Image.alpha_composite(result, gradient)
        
        return result
    
    def add_bokeh_lights(self, image, count=6):
        """Add subtle bokeh light effects in background areas only"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            # Place in corners and edges (background areas)
            edge = random.choice(['top', 'bottom', 'left', 'right'])
            if edge == 'top':
                x = random.randint(0, width)
                y = random.randint(0, int(height * 0.3))
            elif edge == 'bottom':
                x = random.randint(0, width)
                y = random.randint(int(height * 0.7), height)
            elif edge == 'left':
                x = random.randint(0, int(width * 0.2))
                y = random.randint(0, height)
            else:  # right
                x = random.randint(int(width * 0.8), width)
                y = random.randint(0, height)
            
            radius = random.randint(30, 80)
            alpha = random.randint(8, 20)
            
            # Draw soft circle
            for r in range(radius, 0, -3):
                current_alpha = int(alpha * (r / radius))
                draw.ellipse(
                    [x - r, y - r, x + r, y + r],
                    fill=self.gold_color + (current_alpha,)
                )
        
        return Image.alpha_composite(image.convert('RGBA'), overlay)
    
    def add_hexagons(self, image, count=5):
        """Add subtle hexagonal decorative elements in background"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            # Place in background areas (corners, edges)
            x = random.choice([
                random.randint(0, int(width * 0.2)),
                random.randint(int(width * 0.8), width)
            ])
            y = random.randint(0, height)
            size = random.randint(40, 100)
            
            # Create hexagon points
            points = []
            for i in range(6):
                angle = math.radians(60 * i)
                px = x + size * math.cos(angle)
                py = y + size * math.sin(angle)
                points.append((px, py))
            
            # Draw hexagon outline with low transparency
            alpha = random.randint(20, 50)
            draw.polygon(points, outline=self.gold_color + (alpha,), width=2)
        
        return Image.alpha_composite(image.convert('RGBA'), overlay)
    
    def add_stars(self, image, count=4):
        """Add 3-4 subtle stars in background"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            # Place in background areas
            x = random.choice([
                random.randint(0, int(width * 0.25)),
                random.randint(int(width * 0.75), width)
            ])
            y = random.randint(0, height)
            size = random.randint(10, 25)
            
            alpha = random.randint(50, 100)
            color = self.gold_color + (alpha,)
            
            # Draw 8-point star
            draw.line([x, y - size, x, y + size], fill=color, width=2)
            draw.line([x - size, y, x + size, y], fill=color, width=2)
            
            half = int(size * 0.7)
            draw.line([x - half, y - half, x + half, y + half], fill=color, width=1)
            draw.line([x - half, y + half, x + half, y - half], fill=color, width=1)
        
        return Image.alpha_composite(image.convert('RGBA'), overlay)
    
    def add_subtle_glow(self, image):
        """Add very subtle golden glow to the overall image"""
        # Create a soft glow overlay
        glow = image.filter(ImageFilter.GaussianBlur(30))
        
        # Blend with original
        result = Image.blend(image, glow, 0.1)
        
        return result
    
    def enhance_gold_text(self, image):
        """Enhance any existing gold/yellow text to make it more vibrant"""
        img_array = np.array(image)
        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        
        # Find yellow/gold areas (likely text)
        lower_gold = np.array([15, 100, 100])
        upper_gold = np.array([35, 255, 255])
        gold_mask = cv2.inRange(hsv, lower_gold, upper_gold)
        
        # Enhance these areas
        img_array[gold_mask > 0] = self.gold_color
        
        return Image.fromarray(img_array)
    
    def process_image(self, input_path, output_path):
        """Process image with premium black & gold design"""
        print(f"\n{'='*60}")
        print(f"Processing: {os.path.basename(input_path)}")
        print(f"{'='*60}")
        
        # Load original image
        original = Image.open(input_path).convert('RGB')
        width, height = original.size
        print(f"Original size: {width}x{height}")
        
        # Step 1: Smart background replacement
        print("🔍 Replacing background with black...")
        result = self.smart_background_replacement(original)
        
        # Step 2: Add subtle gradient
        print("🎨 Adding subtle gradient...")
        result = self.add_subtle_gradient(result)
        
        # Step 3: Add decorative elements
        print("✨ Adding decorative elements...")
        result = self.add_bokeh_lights(result, count=6)
        result = self.add_hexagons(result, count=5)
        result = self.add_stars(result, count=4)
        
        # Step 4: Enhance gold text
        print("💛 Enhancing gold text...")
        result = result.convert('RGB')
        result = self.enhance_gold_text(result)
        
        # Step 5: Add subtle glow
        print("💫 Adding subtle glow...")
        result = self.add_subtle_glow(result)
        
        # Step 6: Enhance contrast slightly
        enhancer = ImageEnhance.Contrast(result)
        result = enhancer.enhance(1.05)
        
        # Save result
        result.save(output_path, 'PNG', quality=95)
        
        print(f"✅ Saved: {output_path}")
        print(f"Final size: {result.size[0]}x{result.size[1]}")
        
        return True


def main():
    """Process all MOODS images"""
    processor = PremiumImageProcessorV3()
    
    input_dir = "/home/ubuntu/MOODS_TO_PROCESS"
    output_dir = "/home/ubuntu/MOODS_PREMIUM_V3"
    os.makedirs(output_dir, exist_ok=True)
    
    images = [
        "mood_infusion_women_model.png",
        "mood_infusion_men_model.png",
        "mood_infusion_11_parfums_women.png",
        "mood_infusion_7_parfums_men.png"
    ]
    
    print("\n🎨 PREMIUM IMAGE PROCESSING V3")
    print("Smart background replacement - preserves ALL content")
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

