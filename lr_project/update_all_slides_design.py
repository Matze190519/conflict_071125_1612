#!/usr/bin/env python3
"""
Update all 44 slides with Premium Black-White Design:
- Remove golden border
- Add black background outside (body)
- Add white glow around slide container
- Add 8px rounded corners to images
- Add white glow to images
"""

import os
import re
from pathlib import Path

# Source and destination
SOURCE_DIR = Path("/home/ubuntu/LR-BACKUP")
DEST_DIR = Path("/home/ubuntu/LR-Projekt")

def update_slide_design(html_content):
    """Update a single slide's HTML with new design specifications."""
    
    # 1. Remove golden border from .slide-container
    # Replace border-image with no border
    html_content = re.sub(
        r'border:\s*3px\s+solid;[\s\n]*border-image:\s*linear-gradient\([^)]+\)\s*1;',
        '',
        html_content,
        flags=re.MULTILINE
    )
    
    # 2. Add black background to body and center the slide
    body_style = """        body {
            margin: 0;
            padding: 0;
            font-family: 'Montserrat', sans-serif;
            background: #000000;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            overflow: hidden;
        }"""
    
    html_content = re.sub(
        r'body\s*\{[^}]+\}',
        body_style,
        html_content,
        count=1
    )
    
    # 3. Add white glow to .slide-container
    # Find .slide-container style and add box-shadow
    def add_slide_glow(match):
        container_style = match.group(0)
        # Check if box-shadow already exists
        if 'box-shadow:' not in container_style:
            # Add box-shadow before the closing brace
            container_style = container_style.rstrip()
            if container_style.endswith('}'):
                container_style = container_style[:-1]
            container_style += '\n            box-shadow: 0 0 40px rgba(255, 255, 255, 0.3);\n        }'
        return container_style
    
    html_content = re.sub(
        r'\.slide-container\s*\{[^}]+\}',
        add_slide_glow,
        html_content,
        count=1
    )
    
    # 4. Add 8px rounded corners and white glow to images
    # Add styles for images if not present
    image_styles = """
        .main-image,
        .slide-container img:not(.lr-logo):not(.main-logo) {
            border-radius: 8px;
            filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.5));
        }"""
    
    # Check if image styles already exist
    if '.main-image' not in html_content or 'border-radius: 8px' not in html_content:
        # Add before </style>
        html_content = html_content.replace('</style>', image_styles + '\n    </style>')
    
    # 5. Remove .gold-border class from HTML elements
    html_content = re.sub(r'\s*class="gold-border"', '', html_content)
    html_content = re.sub(r'class="([^"]*)\s*gold-border\s*([^"]*)"', r'class="\1 \2"', html_content)
    
    return html_content

def main():
    """Process all slides."""
    print("🚀 Starting design update for all 44 slides...")
    
    # Get all slide files
    slide_files = sorted(SOURCE_DIR.glob("folie_*.html"))
    
    if not slide_files:
        print("❌ No slide files found in", SOURCE_DIR)
        return
    
    print(f"✅ Found {len(slide_files)} slides to process")
    
    updated_count = 0
    
    for slide_file in slide_files:
        try:
            # Read original content
            with open(slide_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Update design
            updated_content = update_slide_design(content)
            
            # Write to destination
            dest_file = DEST_DIR / slide_file.name
            with open(dest_file, 'w', encoding='utf-8') as f:
                f.write(updated_content)
            
            updated_count += 1
            print(f"✅ Updated: {slide_file.name}")
            
        except Exception as e:
            print(f"❌ Error processing {slide_file.name}: {e}")
    
    print(f"\n🎉 DONE! Updated {updated_count}/{len(slide_files)} slides!")
    print(f"📁 Files saved to: {DEST_DIR}")

if __name__ == "__main__":
    main()

