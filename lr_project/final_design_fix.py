#!/usr/bin/env python3
import re
from pathlib import Path

SLIDES_DIR = Path("/home/ubuntu/LR-Projekt")

print("⚡ FINAL DESIGN FIX - ALLE 44 FOLIEN!")

for slide_file in sorted(SLIDES_DIR.glob("folie_[0-9][0-9].html")):
    with open(slide_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Add body background black
    if 'body {' in content and 'background: #000' not in content:
        content = re.sub(
            r'(body\s*\{[^}]*)\}',
            r'\1\n            background: #000;\n        }',
            content
        )
    
    # 2. Remove gold border and add white glow to slide-container
    content = re.sub(
        r'border:\s*3px\s*solid;\s*border-image:\s*linear-gradient\([^)]+\)\s*1;',
        'box-shadow: 0 0 40px rgba(255, 255, 255, 0.3);',
        content
    )
    
    # 3. Center slide-container on page
    if '.slide-container' in content:
        # Add margin auto for centering
        content = re.sub(
            r'(\.slide-container\s*\{[^}]*)(position:\s*relative;)',
            r'\1margin: 0 auto;\n            \2',
            content
        )
    
    # 4. Add drop-shadow to images
    if '.main-image' in content and 'drop-shadow' not in content:
        content = re.sub(
            r'(\.main-image\s*\{[^}]*)\}',
            r'\1\n            filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.5));\n        }',
            content
        )
    
    with open(slide_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ {slide_file.name}")

print("\n🎉 ALLE 44 FOLIEN GEFIXT!")

