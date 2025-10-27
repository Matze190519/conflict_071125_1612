#!/usr/bin/env python3
import re
from pathlib import Path

SLIDES_DIR = Path("/home/ubuntu/LR-Projekt")

print("⚡ Adding glow back to images...")

for slide_file in sorted(SLIDES_DIR.glob("folie_*.html")):
    with open(slide_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add drop-shadow to main images if not present
    if '.main-image' in content and 'drop-shadow' not in content:
        content = re.sub(
            r'(\.main-image\s*\{[^}]*)\}',
            r'\1\n            filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.5));\n        }',
            content
        )
    
    # Add drop-shadow to circle images if not present
    if '.circle-image' in content and 'drop-shadow' not in content:
        content = re.sub(
            r'(\.circle-image\s*\{[^}]*)\}',
            r'\1\n            filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.5));\n        }',
            content
        )
    
    # Fix folie_02 text
    if slide_file.name == "folie_02.html":
        content = re.sub(
            r'Seit <span class="highlight">1985</span> – 40 Jahre Erfahrung',
            r'Über <span class="highlight">40 Jahre</span> Erfahrung – Gegründet 1985',
            content
        )
        content = re.sub(
            r'Made in Germany – <span class="highlight">Premium-Qualität</span>',
            r'<span class="highlight">Premium-Qualität</span> – Made in Germany (Ahlen)',
            content
        )
        content = re.sub(
            r'<span class="highlight">32 Länder</span> – Weltweite Präsenz',
            r'Weltweite Präsenz – Aktiv in <span class="highlight">32 Ländern</span>',
            content
        )
        content = re.sub(
            r'<span class="highlight">1,8 Mrd. €</span> – Ausgezahlte Boni',
            r'Partner-Stärke – Über <span class="highlight">1,8 Mrd. €</span> Boni ausgezahlt',
            content
        )
        # Add 5th bullet point if not exists
        if 'More quality for your life' not in content:
            content = re.sub(
                r'(Boni ausgezahlt</p>)',
                r'\1\n            <p class="text"><i class="fas fa-heart"></i>Zentrales Ziel – <span class="highlight">"More quality for your life"</span></p>',
                content
            )
    
    with open(slide_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ {slide_file.name}")

print("\n🎉 DONE!")

