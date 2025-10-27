#!/usr/bin/env python3
"""
Premium Black & Gold Image Processor V4 - FINAL
Removes ALL purple/pink/gradient backgrounds
Adds golden glow and effects
Preserves ALL content with original colors
"""

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
import random
import math
import os
import cv2

class PremiumImageProcessorV4:
    def __init__(self):
        self.gold_color = (255, 215, 0)  # #FFD700
        self.black_bg = (0, 0, 0)
        
    def remove_purple_pink_background(self, image):
        """
        Remove purple/pink/gradient backgrounds completely
        Replace with pure black
        Preserve people, products, and text
        """
        img_array = np.array(image)
        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        
        # Define ranges for purple/pink/light backgrounds to remove
        # Purple range
        lower_purple = np.array([120, 20, 50])
        upper_purple = np.array([170, 255, 255])
        mask_purple = cv2.inRange(hsv, lower_purple, upper_purple)
        
        # Pink range
        lower_pink = np.array([140, 20, 100])
        upper_pink = np.array([180, 255, 255])
        mask_pink = cv2.inRange(hsv, lower_pink, upper_pink)
        
        # Light/pastel range (high value, low saturation)
        lower_light = np.array([0, 0, 180])
        upper_light = np.array([180, 80, 255])
        mask_light = cv2.inRange(hsv, lower_light, upper_light)
        
        # Combine masks
        background_mask = cv2.bitwise_or(mask_purple, mask_pink)
        background_mask = cv2.bitwise_or(background_mask, mask_light)
        
        # Dilate to catch gradient edges
        kernel = np.ones((5, 5), np.uint8)
        background_mask = cv2.dilate(background_mask, kernel, iterations=2)
        
        # Replace background with black
        result = img_array.copy()
        result[background_mask > 0] = [0, 0, 0]
        
        return Image.fromarray(result)
    
    def enhance_gold_colors(self, image):
        """Make yellow/cream text more golden"""
        img_array = np.array(image)
        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        
        # Find yellow/cream/beige areas (likely text)
        lower_yellow = np.array([10, 30, 100])
        upper_yellow = np.array([40, 255, 255])
        yellow_mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
        
        # Make these areas pure gold
        img_array[yellow_mask > 0] = self.gold_color
        
        return Image.fromarray(img_array)
    
    def add_golden_glow_to_content(self, image):
        """Add golden glow around people and products"""
        img_array = np.array(image)
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        
        # Find non-black content
        _, content_mask = cv2.threshold(gray, 10, 255, cv2.THRESH_BINARY)
        
        # Create glow from content edges
        edges = cv2.Canny(gray, 50, 150)
        
        # Dilate edges for glow effect
        kernel = np.ones((15, 15), np.uint8)
        glow_mask = cv2.dilate(edges, kernel, iterations=2)
        
        # Blur for soft glow
        glow_mask = cv2.GaussianBlur(glow_mask, (25, 25), 0)
        
        # Create golden glow overlay
        glow_overlay = np.zeros_like(img_array)
        glow_overlay[:, :] = self.gold_color
        
        # Apply glow with mask
        alpha = (glow_mask / 255.0 * 0.4)[:, :, np.newaxis]
        result = (img_array * (1 - alpha) + glow_overlay * alpha).astype(np.uint8)
        
        return Image.fromarray(result)
    
    def add_bokeh_lights(self, image, count=6):
        """Add subtle golden bokeh lights in background"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            # Place in background areas (edges)
            edge = random.choice(['top', 'bottom', 'left', 'right'])
            if edge == 'top':
                x = random.randint(0, width)
                y = random.randint(0, int(height * 0.25))
            elif edge == 'bottom':
                x = random.randint(0, width)
                y = random.randint(int(height * 0.75), height)
            elif edge == 'left':
                x = random.randint(0, int(width * 0.15))
                y = random.randint(0, height)
            else:  # right
                x = random.randint(int(width * 0.85), width)
                y = random.randint(0, height)
            
            radius = random.randint(40, 90)
            alpha = random.randint(10, 25)
            
            # Draw soft golden circle
            for r in range(radius, 0, -3):
                current_alpha = int(alpha * (r / radius))
                draw.ellipse(
                    [x - r, y - r, x + r, y + r],
                    fill=self.gold_color + (current_alpha,)
                )
        
        result = image.convert('RGBA')
        return Image.alpha_composite(result, overlay)
    
    def add_hexagons(self, image, count=5):
        """Add subtle golden hexagons in background"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            # Place in corners and edges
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
            
            # Draw hexagon with golden outline
            alpha = random.randint(30, 60)
            draw.polygon(points, outline=self.gold_color + (alpha,), width=2)
        
        result = image.convert('RGBA')
        return Image.alpha_composite(result, overlay)
    
    def add_stars(self, image, count=4):
        """Add 3-4 golden stars in background"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        for _ in range(count):
            # Place in background areas
            x = random.choice([
                random.randint(0, int(width * 0.2)),
                random.randint(int(width * 0.8), width)
            ])
            y = random.randint(0, height)
            size = random.randint(12, 28)
            
            alpha = random.randint(60, 120)
            color = self.gold_color + (alpha,)
            
            # Draw 8-point star
            draw.line([x, y - size, x, y + size], fill=color, width=2)
            draw.line([x - size, y, x + size, y], fill=color, width=2)
            
            half = int(size * 0.7)
            draw.line([x - half, y - half, x + half, y + half], fill=color, width=1)
            draw.line([x - half, y + half, x + half, y - half], fill=color, width=1)
        
        result = image.convert('RGBA')
        return Image.alpha_composite(result, overlay)
    
    def add_subtle_vignette(self, image):
        """Add subtle dark vignette to focus on center"""
        width, height = image.size
        
        # Create vignette
        vignette = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(vignette)
        
        center_x, center_y = width // 2, height // 2
        max_radius = math.sqrt(center_x**2 + center_y**2)
        
        for radius in range(int(max_radius), int(max_radius * 0.6), -5):
            progress = (radius - max_radius * 0.6) / (max_radius * 0.4)
            alpha = int(80 * (1 - progress))
            draw.ellipse(
                [center_x - radius, center_y - radius,
                 center_x + radius, center_y + radius],
                fill=(0, 0, 0, alpha)
            )
        
        result = image.convert('RGBA')
        return Image.alpha_composite(result, vignette)
    
    def process_image(self, input_path, output_path):
        """Process image with premium black & gold design"""
        print(f"\n{'='*60}")
        print(f"Processing: {os.path.basename(input_path)}")
        print(f"{'='*60}")
        
        # Load original
        original = Image.open(input_path).convert('RGB')
        width, height = original.size
        print(f"Original size: {width}x{height}")
        
        # Step 1: Remove purple/pink background
        print("🔍 Removing purple/pink background...")
        result = self.remove_purple_pink_background(original)
        
        # Step 2: Enhance gold colors in text
        print("💛 Enhancing gold text...")
        result = self.enhance_gold_colors(result)
        
        # Step 3: Add golden glow to content
        print("✨ Adding golden glow...")
        result = self.add_golden_glow_to_content(result)
        
        # Step 4: Add decorative elements
        print("🎨 Adding decorative elements...")
        result = self.add_bokeh_lights(result, count=6)
        result = self.add_hexagons(result, count=5)
        result = self.add_stars(result, count=4)
        
        # Step 5: Add subtle vignette
        print("🌟 Adding vignette...")
        result = self.add_subtle_vignette(result)
        
        # Step 6: Final enhancements
        print("💫 Final enhancements...")
        result = result.convert('RGB')
        
        # Slight contrast boost
        enhancer = ImageEnhance.Contrast(result)
        result = enhancer.enhance(1.08)
        
        # Slight brightness adjustment
        enhancer = ImageEnhance.Brightness(result)
        result = enhancer.enhance(1.02)
        
        # Save
        result.save(output_path, 'PNG', quality=95)
        
        print(f"✅ Saved: {output_path}")
        print(f"Final size: {result.size[0]}x{result.size[1]}")
        
        return True


def main():
    """Process all MOODS images"""
    processor = PremiumImageProcessorV4()
    
    input_dir = "/home/ubuntu/MOODS_TO_PROCESS"
    output_dir = "/home/ubuntu/MOODS_FINAL"
    os.makedirs(output_dir, exist_ok=True)
    
    images = [
        "mood_infusion_women_model.png",
        "mood_infusion_men_model.png",
        "mood_infusion_11_parfums_women.png",
        "mood_infusion_7_parfums_men.png"
    ]
    
    print("\n🎨 PREMIUM IMAGE PROCESSING V4 - FINAL")
    print("Complete purple/pink removal + golden effects")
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

