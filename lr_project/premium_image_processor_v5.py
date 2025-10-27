#!/usr/bin/env python3
"""
Premium Black & Gold Image Processor V5 - SIMPLE & EFFECTIVE
Simple color replacement: Purple/Pink/Light → Black
Everything else stays EXACTLY as it is
Then add subtle golden decorative elements
"""

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
import random
import math
import os
import cv2

class PremiumImageProcessorV5:
    def __init__(self):
        self.gold_color = (255, 215, 0)  # #FFD700
        self.black_bg = (0, 0, 0)
        
    def simple_background_replacement(self, image):
        """
        Simple approach: Replace specific background colors with black
        Leave everything else UNTOUCHED
        """
        img_array = np.array(image)
        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        
        # Create mask for background colors only
        # We want to replace: purple, pink, light blue, light gray gradients
        
        # Method: Find pixels with HIGH brightness and LOW-MEDIUM saturation
        # These are typically gradient backgrounds
        # People and products have either high saturation or medium brightness
        
        # Background characteristics:
        # - High value (brightness) > 150
        # - Low to medium saturation < 100
        # OR specific purple/pink hues
        
        # Create multiple masks
        masks = []
        
        # Mask 1: Light/pastel colors (gradient backgrounds)
        lower_light = np.array([0, 0, 150])
        upper_light = np.array([180, 100, 255])
        mask_light = cv2.inRange(hsv, lower_light, upper_light)
        masks.append(mask_light)
        
        # Mask 2: Purple hues
        lower_purple1 = np.array([125, 10, 80])
        upper_purple1 = np.array([155, 255, 255])
        mask_purple = cv2.inRange(hsv, lower_purple1, upper_purple1)
        masks.append(mask_purple)
        
        # Mask 3: Pink hues
        lower_pink = np.array([155, 10, 80])
        upper_pink = np.array([180, 255, 255])
        mask_pink = cv2.inRange(hsv, lower_pink, upper_pink)
        masks.append(mask_pink)
        
        # Combine all masks
        combined_mask = masks[0]
        for mask in masks[1:]:
            combined_mask = cv2.bitwise_or(combined_mask, mask)
        
        # Apply some morphological operations to clean up
        kernel = np.ones((3, 3), np.uint8)
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel)
        
        # Replace masked areas with black
        result = img_array.copy()
        result[combined_mask > 0] = [0, 0, 0]
        
        return Image.fromarray(result)
    
    def add_subtle_decorations(self, image):
        """Add very subtle golden decorations in background areas only"""
        width, height = image.size
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        # Add 6 bokeh lights in corners
        for _ in range(6):
            edge = random.choice(['corner_tl', 'corner_tr', 'corner_bl', 'corner_br', 'left', 'right'])
            if edge == 'corner_tl':
                x = random.randint(0, int(width * 0.2))
                y = random.randint(0, int(height * 0.2))
            elif edge == 'corner_tr':
                x = random.randint(int(width * 0.8), width)
                y = random.randint(0, int(height * 0.2))
            elif edge == 'corner_bl':
                x = random.randint(0, int(width * 0.2))
                y = random.randint(int(height * 0.8), height)
            elif edge == 'corner_br':
                x = random.randint(int(width * 0.8), width)
                y = random.randint(int(height * 0.8), height)
            elif edge == 'left':
                x = random.randint(0, int(width * 0.15))
                y = random.randint(0, height)
            else:  # right
                x = random.randint(int(width * 0.85), width)
                y = random.randint(0, height)
            
            radius = random.randint(40, 80)
            alpha = random.randint(8, 18)
            
            # Draw soft golden circle
            for r in range(radius, 0, -4):
                current_alpha = int(alpha * (r / radius))
                draw.ellipse(
                    [x - r, y - r, x + r, y + r],
                    fill=self.gold_color + (current_alpha,)
                )
        
        # Add 5 hexagons in corners
        for _ in range(5):
            x = random.choice([
                random.randint(0, int(width * 0.15)),
                random.randint(int(width * 0.85), width)
            ])
            y = random.choice([
                random.randint(0, int(height * 0.3)),
                random.randint(int(height * 0.7), height)
            ])
            size = random.randint(50, 90)
            
            points = []
            for i in range(6):
                angle = math.radians(60 * i)
                px = x + size * math.cos(angle)
                py = y + size * math.sin(angle)
                points.append((px, py))
            
            alpha = random.randint(25, 50)
            draw.polygon(points, outline=self.gold_color + (alpha,), width=2)
        
        # Add 4 stars in corners
        for _ in range(4):
            x = random.choice([
                random.randint(0, int(width * 0.15)),
                random.randint(int(width * 0.85), width)
            ])
            y = random.choice([
                random.randint(0, int(height * 0.25)),
                random.randint(int(height * 0.75), height)
            ])
            size = random.randint(15, 30)
            
            alpha = random.randint(60, 100)
            color = self.gold_color + (alpha,)
            
            # 8-point star
            draw.line([x, y - size, x, y + size], fill=color, width=2)
            draw.line([x - size, y, x + size, y], fill=color, width=2)
            half = int(size * 0.7)
            draw.line([x - half, y - half, x + half, y + half], fill=color, width=1)
            draw.line([x - half, y + half, x + half, y - half], fill=color, width=1)
        
        result = image.convert('RGBA')
        return Image.alpha_composite(result, overlay)
    
    def process_image(self, input_path, output_path):
        """Process image with simple but effective approach"""
        print(f"\n{'='*60}")
        print(f"Processing: {os.path.basename(input_path)}")
        print(f"{'='*60}")
        
        # Load original
        original = Image.open(input_path).convert('RGB')
        width, height = original.size
        print(f"Original size: {width}x{height}")
        
        # Step 1: Simple background replacement
        print("🔍 Replacing background colors with black...")
        result = self.simple_background_replacement(original)
        
        # Step 2: Add subtle decorations
        print("✨ Adding subtle golden decorations...")
        result = self.add_subtle_decorations(result)
        
        # Step 3: Very slight contrast enhancement
        print("💫 Final touch...")
        result = result.convert('RGB')
        enhancer = ImageEnhance.Contrast(result)
        result = enhancer.enhance(1.03)
        
        # Save
        result.save(output_path, 'PNG', quality=95)
        
        print(f"✅ Saved: {output_path}")
        print(f"Final size: {result.size[0]}x{result.size[1]}")
        
        return True


def main():
    """Process all MOODS images"""
    processor = PremiumImageProcessorV5()
    
    input_dir = "/home/ubuntu/MOODS_TO_PROCESS"
    output_dir = "/home/ubuntu/MOODS_V5_SIMPLE"
    os.makedirs(output_dir, exist_ok=True)
    
    images = [
        "mood_infusion_women_model.png",
        "mood_infusion_men_model.png",
        "mood_infusion_11_parfums_women.png",
        "mood_infusion_7_parfums_men.png"
    ]
    
    print("\n🎨 PREMIUM IMAGE PROCESSING V5 - SIMPLE & EFFECTIVE")
    print("Simple color replacement + subtle decorations")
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

