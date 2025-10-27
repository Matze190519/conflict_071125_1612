#!/usr/bin/env python3
"""
Standardize ALL slides to match Folie 2 design exactly
"""
import re
import os
from pathlib import Path

# MASTER VALUES FROM FOLIE 2
MASTER_CSS = {
    'container_bg': '#000000',
    'box_shadow': '0 0 40px rgba(255, 255, 255, 0.3)',
    'border_radius': '8px',
    'headline_gradient': 'linear-gradient(135deg, #8B6E2C 0%, #B99951 20%, #D9C77E 40%, #D9C77E 60%, #B99951 80%, #8B6E2C 100%)',
    'image_drop_shadow': 'drop-shadow(0 0 20px rgba(255, 255, 255, 0.5))',
    'watermark_opacity': '0.03',
    'icon_gradient': 'linear-gradient(135deg, #8B6E2C 0%, #D9C77E 50%, #8B6E2C 100%)'
}

def update_css_in_file(file_path):
    """Update CSS values in a single HTML file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Update container background
    bg = MASTER_CSS['container_bg']
    content = re.sub(
        r'(\.slide-container\s*{[^}]*background:\s*)[^;]+(;)',
        lambda m: m.group(1) + bg + m.group(2),
        content
    )
    
    # Update box-shadow
    shadow = MASTER_CSS['box_shadow']
    content = re.sub(
        r'(box-shadow:\s*)[^;]+(;)',
        lambda m: m.group(1) + shadow + m.group(2),
        content
    )
    
    # Update border-radius
    radius = MASTER_CSS['border_radius']
    content = re.sub(
        r'(\.slide-container[^{]*{[^}]*border-radius:\s*)[^;]+(;)',
        lambda m: m.group(1) + radius + m.group(2),
        content
    )
    
    # Update headline gradient
    headline_grad = MASTER_CSS['headline_gradient']
    content = re.sub(
        r'(\.headline[^{]*{[^}]*background:\s*)linear-gradient\([^)]+\)',
        lambda m: m.group(1) + headline_grad,
        content
    )
    
    # Update image drop-shadow
    drop_shadow = MASTER_CSS['image_drop_shadow']
    content = re.sub(
        r'(\.main-image[^{]*{[^}]*filter:\s*)[^;]+(;)',
        lambda m: m.group(1) + drop_shadow + m.group(2),
        content
    )
    
    # Update watermark opacity
    opacity = MASTER_CSS['watermark_opacity']
    content = re.sub(
        r'(\.watermark-logo[^{]*{[^}]*opacity:\s*)[^;]+(;)',
        lambda m: m.group(1) + opacity + m.group(2),
        content
    )
    
    # Update icon gradient (fact-icon, bullet-icon, etc.)
    icon_grad = MASTER_CSS['icon_gradient']
    content = re.sub(
        r'(\.(?:fact-icon|bullet-icon)[^{]*{[^}]*background:\s*)linear-gradient\([^)]+\)',
        lambda m: m.group(1) + icon_grad,
        content
    )
    
    # Only write if changed
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    projekt_dir = Path('/home/ubuntu/LR-Projekt')
    
    # Find all folie_*.html files
    folie_files = sorted(projekt_dir.glob('folie_*.html'))
    folie_files = [f for f in folie_files if not f.name.endswith('_TEMP.html') and not f.name.endswith('.old')]
    
    print(f"Found {len(folie_files)} slide files")
    print(f"\nApplying MASTER CSS from Folie 2:")
    for key, val in MASTER_CSS.items():
        print(f"  {key}: {val}")
    print()
    
    updated_count = 0
    for folie_file in folie_files:
        if folie_file.name == 'folie_02.html':
            print(f"✓ {folie_file.name} - MASTER (skipped)")
            continue
        
        if update_css_in_file(folie_file):
            print(f"✓ {folie_file.name} - UPDATED")
            updated_count += 1
        else:
            print(f"○ {folie_file.name} - no changes")
    
    print(f"\n✅ Updated {updated_count} files")

if __name__ == '__main__':
    main()

