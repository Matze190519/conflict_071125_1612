#!/usr/bin/env python3
"""
Standardize ALL slides to match Folie 2 design exactly - Version 2
Replaces ALL occurrences of gradients, not just specific classes
"""
import re
import os
from pathlib import Path

# MASTER VALUES FROM FOLIE 2
MASTER_GRADIENT = 'linear-gradient(135deg, #8B6E2C 0%, #B99951 20%, #D9C77E 40%, #D9C77E 60%, #B99951 80%, #8B6E2C 100%)'
MASTER_WATERMARK_OPACITY = '0.03'
MASTER_BOX_SHADOW = '0 0 40px rgba(255, 255, 255, 0.3)'
MASTER_DROP_SHADOW = 'drop-shadow(0 0 20px rgba(255, 255, 255, 0.5))'

def update_css_in_file(file_path):
    """Update CSS values in a single HTML file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Replace ALL linear-gradient occurrences with the master gradient
    # This catches gradients in ANY CSS class
    content = re.sub(
        r'linear-gradient\(135deg,\s*#[0-9A-Fa-f]{6}[^)]+\)',
        MASTER_GRADIENT,
        content
    )
    
    # Update watermark opacity
    content = re.sub(
        r'(\.watermark-logo[^{]*{[^}]*opacity:\s*)[0-9.]+',
        lambda m: m.group(1) + MASTER_WATERMARK_OPACITY,
        content
    )
    
    # Update box-shadow
    content = re.sub(
        r'(box-shadow:\s*)0\s+0\s+\d+px\s+rgba\([^)]+\)',
        lambda m: m.group(1) + MASTER_BOX_SHADOW,
        content
    )
    
    # Update drop-shadow
    content = re.sub(
        r'(filter:\s*)drop-shadow\([^)]+\)',
        lambda m: m.group(1) + MASTER_DROP_SHADOW,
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
    print(f"  Gradient: {MASTER_GRADIENT}")
    print(f"  Watermark opacity: {MASTER_WATERMARK_OPACITY}")
    print(f"  Box shadow: {MASTER_BOX_SHADOW}")
    print(f"  Drop shadow: {MASTER_DROP_SHADOW}")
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

