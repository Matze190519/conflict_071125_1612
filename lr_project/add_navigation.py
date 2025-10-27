#!/usr/bin/env python3
"""Add navigation arrows to all slides"""

import os
import re

# Navigation HTML to insert before </body>
NAVIGATION_HTML_TEMPLATE = '''
    <!-- Navigation Controls -->
    <div style="position: fixed; bottom: 30px; left: 50%; transform: translateX(-50%); z-index: 10000; display: flex; gap: 20px; background: rgba(0,0,0,0.8); padding: 15px 30px; border-radius: 50px; border: 2px solid #FFD700; box-shadow: 0 5px 30px rgba(255,215,0,0.3);">
        <a href="{prev_file}" id="prevBtn" style="display: flex; align-items: center; justify-content: center; width: 50px; height: 50px; background: linear-gradient(135deg, #FFD700, #FFF4A3); color: #000; border-radius: 50%; text-decoration: none; font-size: 24px; font-weight: bold; transition: all 0.3s ease; box-shadow: 0 3px 10px rgba(255,215,0,0.4);" onmouseover="this.style.transform='scale(1.1)'; this.style.boxShadow='0 5px 20px rgba(255,215,0,0.6)';" onmouseout="this.style.transform='scale(1)'; this.style.boxShadow='0 3px 10px rgba(255,215,0,0.4)';">
            ←
        </a>
        <a href="PRAESENTATION_UEBERSICHT.html" style="display: flex; align-items: center; justify-content: center; width: 50px; height: 50px; background: linear-gradient(135deg, #FFD700, #FFF4A3); color: #000; border-radius: 50%; text-decoration: none; font-size: 20px; font-weight: bold; transition: all 0.3s ease; box-shadow: 0 3px 10px rgba(255,215,0,0.4);" onmouseover="this.style.transform='scale(1.1)'; this.style.boxShadow='0 5px 20px rgba(255,215,0,0.6)';" onmouseout="this.style.transform='scale(1)'; this.style.boxShadow='0 3px 10px rgba(255,215,0,0.4)';" title="Zur Übersicht">
            ⊞
        </a>
        <a href="{next_file}" id="nextBtn" style="display: flex; align-items: center; justify-content: center; width: 50px; height: 50px; background: linear-gradient(135deg, #FFD700, #FFF4A3); color: #000; border-radius: 50%; text-decoration: none; font-size: 24px; font-weight: bold; transition: all 0.3s ease; box-shadow: 0 3px 10px rgba(255,215,0,0.4);" onmouseover="this.style.transform='scale(1.1)'; this.style.boxShadow='0 5px 20px rgba(255,215,0,0.6)';" onmouseout="this.style.transform='scale(1)'; this.style.boxShadow='0 3px 10px rgba(255,215,0,0.4)';">
            →
        </a>
    </div>
    
    <!-- Keyboard Navigation -->
    <script>
        document.addEventListener('keydown', function(e) {
            if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') {
                document.getElementById('prevBtn').click();
            } else if (e.key === 'ArrowRight' || e.key === 'ArrowDown' || e.key === ' ') {
                e.preventDefault();
                document.getElementById('nextBtn').click();
            } else if (e.key === 'Escape') {
                window.location.href = 'PRAESENTATION_UEBERSICHT.html';
            }
        });
    </script>
'''

def add_navigation_to_slides():
    """Add navigation to all slides"""
    
    project_dir = '/home/ubuntu/LR-Projekt'
    
    # Get all slide files
    slides = []
    for i in range(1, 45):
        filename = f'folie_{i:02d}.html'
        filepath = os.path.join(project_dir, filename)
        if os.path.exists(filepath):
            slides.append((i, filename, filepath))
    
    print(f"Found {len(slides)} slides")
    
    # Process each slide
    for idx, (slide_num, filename, filepath) in enumerate(slides):
        # Determine prev/next files
        if idx == 0:
            prev_file = slides[-1][1]  # Last slide
        else:
            prev_file = slides[idx - 1][1]
        
        if idx == len(slides) - 1:
            next_file = slides[0][1]  # First slide
        else:
            next_file = slides[idx + 1][1]
        
        # Read file
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove existing navigation if present
        content = re.sub(r'<!-- Navigation Controls -->.*?</script>', '', content, flags=re.DOTALL)
        
        # Insert navigation before </body>
        nav_html = NAVIGATION_HTML_TEMPLATE.replace('{prev_file}', prev_file).replace('{next_file}', next_file)
        
        if '</body>' in content:
            content = content.replace('</body>', nav_html + '\n</body>')
        else:
            # If no </body>, append at end
            content += nav_html
        
        # Write back
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✓ {filename} (← {prev_file} | → {next_file})")
    
    print(f"\n✅ Added navigation to {len(slides)} slides!")
    print("\nKeyboard shortcuts:")
    print("  ← / ↑  = Previous slide")
    print("  → / ↓ / Space = Next slide")
    print("  Esc = Back to overview")

if __name__ == '__main__':
    add_navigation_to_slides()

