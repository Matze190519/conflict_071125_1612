#!/usr/bin/env python3
import re
from pathlib import Path

SLIDES_DIR = Path("/home/ubuntu/LR-Projekt")

print("⚡ Removing white glow from all images...")

for slide_file in sorted(SLIDES_DIR.glob("folie_*.html")):
    with open(slide_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove drop-shadow filter from images
    content = re.sub(
        r'filter:\s*drop-shadow\([^)]+\);?',
        '',
        content
    )
    
    # Remove any box-shadow from image wrappers
    content = re.sub(
        r'\.image-wrapper[^{]*\{[^}]*box-shadow:[^;]+;',
        lambda m: m.group(0).replace(re.search(r'box-shadow:[^;]+;', m.group(0)).group(0), ''),
        content
    )
    
    with open(slide_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ {slide_file.name}")

print("\n🎉 GLOW REMOVED FROM ALL SLIDES!")

