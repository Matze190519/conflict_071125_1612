#!/usr/bin/env python3
"""
Gemini 2.5 Flash Image Processor
Using OpenAI-compatible API to process images with Gemini
"""

from openai import OpenAI
import base64
import os
import json

class GeminiImageProcessor:
    def __init__(self):
        # Initialize OpenAI client (configured for Gemini via env vars)
        self.client = OpenAI()
        self.model = "gemini-2.5-flash"
        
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
   - Only TEXT can be changed to gold color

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

IMPORTANT: Return the edited image, not a description. Actually create and return the edited image."""

    def encode_image(self, image_path):
        """Encode image to base64"""
        with open(image_path, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')
    
    def process_image(self, input_path, output_path):
        """Process image using Gemini"""
        print(f"\n{'='*60}")
        print(f"Processing: {os.path.basename(input_path)}")
        print(f"{'='*60}")
        
        # Encode image
        print("📤 Encoding image...")
        image_data = self.encode_image(input_path)
        
        print(f"📊 Image size: {len(image_data)} bytes (base64)")
        print(f"🤖 Sending to Gemini 2.5 Flash...")
        
        try:
            # Call Gemini via OpenAI-compatible API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": self.design_prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{image_data}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=4096
            )
            
            print(f"✅ Response received!")
            
            # Check response
            if response.choices and len(response.choices) > 0:
                content = response.choices[0].message.content
                
                # Try to extract image from response
                # Gemini might return base64 image or description
                if "base64" in content or content.startswith("/9j") or content.startswith("iVBOR"):
                    # Decode and save
                    image_bytes = base64.b64decode(content)
                    with open(output_path, 'wb') as f:
                        f.write(image_bytes)
                    print(f"✅ Saved: {output_path}")
                    return True
                else:
                    print(f"⚠️  Gemini returned text instead of image:")
                    print(f"Response: {content[:500]}")
                    return False
            else:
                print(f"❌ No response from Gemini")
                return False
                
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
            return False


def main():
    """Process MOODS images with Gemini"""
    processor = GeminiImageProcessor()
    
    input_dir = "/home/ubuntu/MOODS_TO_PROCESS"
    output_dir = "/home/ubuntu/MOODS_GEMINI"
    os.makedirs(output_dir, exist_ok=True)
    
    images = [
        "mood_infusion_women_model.png",
        "mood_infusion_men_model.png",
        "mood_infusion_11_parfums_women.png",
        "mood_infusion_7_parfums_men.png"
    ]
    
    print("\n🤖 GEMINI 2.5 FLASH IMAGE PROCESSING")
    print(f"Input: {input_dir}")
    print(f"Output: {output_dir}")
    
    success_count = 0
    for img in images:
        input_path = os.path.join(input_dir, img)
        output_path = os.path.join(output_dir, img)
        
        if processor.process_image(input_path, output_path):
            success_count += 1
    
    print(f"\n{'='*60}")
    print(f"✅ COMPLETED: {success_count}/{len(images)} images processed")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()

