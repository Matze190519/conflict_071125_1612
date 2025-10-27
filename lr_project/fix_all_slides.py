#!/usr/bin/env python3
import re
from pathlib import Path

SLIDES_DIR = Path("/home/ubuntu/LR-Projekt")

print("⚡ Fixing all slides...")

for slide_file in sorted(SLIDES_DIR.glob("folie_*.html")):
    with open(slide_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Remove white background from main logo on folie_01
    if slide_file.name == "folie_01.html":
        # Add CSS to make logo background transparent
        content = re.sub(
            r'(\.main-logo \{[^}]+)\}',
            r'\1\n            background: transparent;\n        }',
            content
        )
    
    # 2. Process all images with rounded corners + glow via CSS
    # Update CSS for all images
    if '.main-image' in content and 'border-radius: 8px' not in content:
        # Add image styling before </style>
        image_css = """
        .main-image {
            border-radius: 8px !important;
            filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.5));
        }
        .circle-image {
            border-radius: 8px !important;
            filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.5));
        }"""
        content = content.replace('</style>', image_css + '\n    </style>')
    
    # Write back
    with open(slide_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ {slide_file.name}")

print("\n🎉 ALL SLIDES FIXED!")

