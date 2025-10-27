#!/usr/bin/env python3
"""
Apply Folie 2 design template to all slides
"""

import os
import re
from pathlib import Path

# Design template CSS from Folie 2
DESIGN_TEMPLATE = """        body {
            margin: 0;
            padding: 0;
            font-family: 'Montserrat', sans-serif;
            overflow: hidden;
            background: #000;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .slide-container {
            width: 1280px;
            min-height: 720px;
            background: #000000;
            position: relative;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 40px;
            padding: 80px 60px;
            box-sizing: border-box;
            box-shadow: 0 0 40px rgba(255, 255, 255, 0.3);
            border-radius: 8px;
            overflow: hidden;
            align-items: center;
        }
        .lr-logo {
            position: absolute;
            top: 30px;
            right: 30px;
            height: 50px;
            width: auto;
            z-index: 10;
        }
        .watermark-logo {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            height: 500px;
            width: auto;
            opacity: 0.03;
            z-index: 1;
        }
        .content-left {
            position: relative;
            z-index: 5;
        }
        .headline {
            font-size: 36px;
            font-weight: 900;
            background: linear-gradient(135deg, #8B6E2C 0%, #B99951 20%, #D9C77E 40%, #D9C77E 60%, #B99951 80%, #8B6E2C 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            line-height: 1.2;
            margin-bottom: 40px;
        }
        .content-right {
            position: relative;
            z-index: 5;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .main-image {
            width: 100%;
            height: auto;
            max-height: 500px;
            object-fit: contain;
            display: block;
            border-radius: 8px;
            filter: drop-shadow(0 0 20px rgba(255, 255, 255, 0.5));
        }"""

PARTICLES_HTML = """        <div class="particles">
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
            <div class="particle"></div>
        </div>"""

LOGOS_HTML = """        <img src="assets/images/lr_40_jahre_simple.png" alt="LR 40 Jahre" class="lr-logo">
        <img src="assets/images/team_logo.png" alt="Watermark" class="watermark-logo">"""

def apply_design_to_slide(filepath):
    """Apply Folie 2 design to a single slide"""
    
    print(f"Processing: {filepath.name}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Skip if already has the correct design markers
    if 'box-shadow: 0 0 40px rgba(255, 255, 255, 0.3)' in content and 'opacity: 0.03' in content:
        print(f"  ✓ Already has correct design")
        return
    
    # Add Montserrat font if missing
    if 'Montserrat' not in content:
        content = content.replace(
            '<head>',
            '<head>\n    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700;900&display=swap" rel="stylesheet">'
        )
    
    # Add Font Awesome if missing
    if 'font-awesome' not in content:
        content = content.replace(
            '<head>',
            '<head>\n    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">'
        )
    
    # Add wow-effects.css if missing
    if 'wow-effects.css' not in content:
        content = content.replace(
            '</style>',
            '</style>\n    <link rel="stylesheet" href="assets/css/wow-effects.css">'
        )
    
    # Update body and slide-container styles
    # Remove old body styles
    content = re.sub(
        r'body\s*{[^}]*}',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Remove old slide-container styles
    content = re.sub(
        r'\.slide-container\s*{[^}]*}',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Remove old logo styles
    content = re.sub(
        r'\.lr-logo\s*{[^}]*}',
        '',
        content,
        flags=re.DOTALL
    )
    
    content = re.sub(
        r'\.watermark-logo\s*{[^}]*}',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Insert new design template
    content = content.replace(
        '<style>',
        f'<style>\n{DESIGN_TEMPLATE}'
    )
    
    # Add particles if missing
    if '<div class="particles">' not in content:
        content = content.replace(
            '<div class="slide-container">',
            f'<div class="slide-container">\n{PARTICLES_HTML}'
        )
    
    # Update logos
    if 'lr_40_jahre_simple.png' not in content:
        # Remove old logo references
        content = re.sub(
            r'<img[^>]*class="lr-logo"[^>]*>',
            '',
            content
        )
        content = re.sub(
            r'<img[^>]*class="watermark-logo"[^>]*>',
            '',
            content
        )
        
        # Add new logos after particles
        content = content.replace(
            '</div>\n\n        <img',
            f'</div>\n\n{LOGOS_HTML}\n        \n        <img'
        )
        
        if '</div>\n\n        <img' not in content:
            content = content.replace(
                '</div>',
                f'</div>\n\n{LOGOS_HTML}',
                1
            )
    
    # Write back
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"  ✓ Design applied")

def main():
    project_dir = Path('/home/ubuntu/LR-Projekt')
    
    # Get all slide files
    slides = sorted(project_dir.glob('folie_*.html'))
    
    # Filter out TEST, moods, old, deleted files
    slides = [s for s in slides if not any(x in s.name for x in ['TEST', 'moods', '.old', '.deleted'])]
    
    print(f"Found {len(slides)} slides to process\n")
    
    for slide in slides:
        try:
            apply_design_to_slide(slide)
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    print(f"\n✅ Design applied to {len(slides)} slides!")

if __name__ == '__main__':
    main()

