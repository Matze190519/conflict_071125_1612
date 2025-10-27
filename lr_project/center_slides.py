#!/usr/bin/env python3
import re
from pathlib import Path

SLIDES_DIR = Path("/home/ubuntu/LR-Projekt")

for slide_file in sorted(SLIDES_DIR.glob("folie_[0-9][0-9].html")):
    with open(slide_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add body centering
    if 'body {' in content:
        content = re.sub(
            r'body\s*\{',
            'body {\n            display: flex;\n            justify-content: center;\n            align-items: center;\n            min-height: 100vh;',
            content,
            count=1
        )
    
    with open(slide_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ {slide_file.name}")

print("🎉 DONE!")

