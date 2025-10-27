#!/usr/bin/env python3
"""
Google Gemini Image Processor
Using native Google Generative AI API
"""

import google.generativeai as genai
from PIL import Image
import os
import time

class GoogleGeminiProcessor:
    def __init__(self, api_key):
        # Configure Gemini
        genai.configure(api_key=api_key)
        
        # Use Gemini Pro Vision for image understanding
        self.model = genai.GenerativeModel('gemini-1.5-pro')
        
        # Design prompt with STRICT requirements
        self.design_prompt = """Transform this image with a premium black-and-gold luxury design.

CRITICAL REQUIREMENTS (ABSOLUTELY NON-NEGOTIABLE):

1. BLACK BACKGROUND ONLY:
   - Replace the entire purple/pink/gradient background with pure black (#000000)
   - Keep ALL original content (people, products, text) EXACTLY as they are

2. ABSOLUTELY NO FRAMES:
   - Do NOT add any golden frames, borders, or edge decorations around the image
   - The slide already has frames, so the image must NOT have frames

3. PRESERVE ORIGINAL PRODUCTS:
   - Keep all products EXACTLY as they are in the original
   - Do NOT recreate, redraw, or modify any products
   - Products must look identical to the original

4. PRESERVE ORIGINAL COLORS:
   - Products must keep their original colors
   - White products stay white (NOT gold)
   - Silver products stay silver (NOT gold)
   - Only TEXT can be changed to gold color (#FFD700)

5. EXACT ORIGINAL DIMENSIONS:
   - Maintain the precise original image dimensions
   - No padding, no resizing, no cropping
   - Output must be exactly the same size as input

6. PRESERVE CIRCLES:
   - Any circular elements must remain perfectly circular
   - No distortion, no ovals

MINIMAL DECORATIVE ELEMENTS (very subtle in background only):
- Add only 3-4 small stars in the background corners (NOT 8, NOT more)
- Add 5 small hexagons in the background corners (subtle, transparent)
- Add subtle glass/crystal effect elements (very transparent)
- Gold accents (#FFD700) ONLY on existing text elements
- Soft glow effects around main content (golden/white, very subtle)

WHAT MUST REMAIN UNCHANGED:
- All product images (bottles, packages, etc.) - exact originals with original colors
- All people/models - exact originals
- Product colors (white/silver/colored products stay as they are)
- Image dimensions and aspect ratio
- Circular shapes must stay perfectly circular
- Text content (only color can change to gold)

The result should look premium and luxurious with a black background and minimal gold accents, but WITHOUT any frames and WITH all original products and colors perfectly preserved.

IMPORTANT: Generate and return the edited image, not a description. Actually create and return the edited image."""

    def process_image(self, input_path, output_path):
        """Process image using Google Gemini"""
        print(f"\n{'='*60}")
        print(f"Processing: {os.path.basename(input_path)}")
        print(f"{'='*60}")
        
        # Load image
        print("📤 Loading image...")
        img = Image.open(input_path)
        original_size = img.size
        print(f"Original size: {original_size[0]}x{original_size[1]}")
        
        print(f"🤖 Sending to Google Gemini...")
        
        try:
            # Generate content with image
            response = self.model.generate_content(
                [self.design_prompt, img],
                generation_config=genai.types.GenerationConfig(
                    temperature=0.4,
                )
            )
            
            print(f"✅ Response received!")
            
            # Check if response contains an image
            if hasattr(response, 'parts'):
                for part in response.parts:
                    if hasattr(part, 'inline_data'):
                        # Extract image data
                        image_data = part.inline_data.data
                        mime_type = part.inline_data.mime_type
                        
                        # Save image
                        with open(output_path, 'wb') as f:
                            f.write(image_data)
                        
                        print(f"✅ Saved: {output_path}")
                        return True
            
            # If no image in response, check text
            if response.text:
                print(f"⚠️  Gemini returned text instead of image:")
                print(f"Response: {response.text[:500]}")
                
                # Gemini might not support image generation in this way
                print(f"\n💡 Note: Gemini may not support image editing via this API")
                print(f"   It can only analyze and describe images, not generate new ones")
                return False
            
            print(f"❌ No image in response")
            return False
                
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
            return False


def main():
    """Process MOODS images with Google Gemini"""
    
    # API Key
    api_key = "AIzaSyAb5qSCinwYW0yoSnlxS2dks1WgL-TaeAE"
    
    processor = GoogleGeminiProcessor(api_key)
    
    input_dir = "/home/ubuntu/MOODS_TO_PROCESS"
    output_dir = "/home/ubuntu/MOODS_GOOGLE_GEMINI"
    os.makedirs(output_dir, exist_ok=True)
    
    # Test with just one image first
    test_image = "mood_infusion_women_model.png"
    
    print("\n🤖 GOOGLE GEMINI IMAGE PROCESSING")
    print(f"Input: {input_dir}")
    print(f"Output: {output_dir}")
    print(f"\n🧪 Testing with: {test_image}")
    
    input_path = os.path.join(input_dir, test_image)
    output_path = os.path.join(output_dir, test_image)
    
    success = processor.process_image(input_path, output_path)
    
    if success:
        print(f"\n✅ SUCCESS! Image processed successfully!")
        print(f"Now processing remaining images...")
        
        # Process remaining images
        remaining_images = [
            "mood_infusion_men_model.png",
            "mood_infusion_11_parfums_women.png",
            "mood_infusion_7_parfums_men.png"
        ]
        
        success_count = 1
        for img in remaining_images:
            input_path = os.path.join(input_dir, img)
            output_path = os.path.join(output_dir, img)
            
            if processor.process_image(input_path, output_path):
                success_count += 1
            
            time.sleep(2)  # Rate limiting
        
        print(f"\n{'='*60}")
        print(f"✅ COMPLETED: {success_count}/4 images processed")
        print(f"{'='*60}")
    else:
        print(f"\n❌ FAILED: Gemini cannot generate/edit images")
        print(f"Gemini can only analyze images, not create or edit them")


if __name__ == "__main__":
    main()

