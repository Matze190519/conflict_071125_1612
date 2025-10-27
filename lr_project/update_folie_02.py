from pathlib import Path
import re

# Read folie_02
f2 = Path("/home/ubuntu/LR-Projekt/folie_02.html").read_text()

# Update image path
f2 = re.sub(r'src="assets/images/[^"]*"', 'src="assets/images/lr_building_final.png"', f2, count=1)

# Update headline (remove glow animation)
f2 = re.sub(
    r'class="headline"',
    'class="headline-no-glow"',
    f2
)

# Add CSS for headline-no-glow (no animation)
css_insert = """        .headline-no-glow {
            font-size: 48px;
            font-weight: 900;
            text-transform: uppercase;
            letter-spacing: 3px;
            margin-bottom: 40px;
            background: linear-gradient(135deg, #9B7E3C 0%, #C9A961 15%, #E9D78E 30%, #F4E4A6 45%, #E9D78E 55%, #D5B455 70%, #C9A961 85%, #9B7E3C 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            position: relative;
            z-index: 5;
        }
"""

# Insert before closing </style>
f2 = f2.replace('</style>', css_insert + '    </style>')

# Update text content
new_text = """                <div class="headline-no-glow">40 JAHRE ERFOLG & STABILITÄT</div>
                <div class="text"><i>✓</i> Über 40 Jahre Erfahrung – Das Unternehmen wurde 1985 gegründet</div>
                <div class="text"><i>✓</i> Premium-Qualität – Produktion "Made in Germany" (Ahlen)</div>
                <div class="text"><i>✓</i> Weltweite Präsenz – Aktiv in 32 Ländern</div>
                <div class="text"><i>✓</i> Partner-Stärke – Bereits über 1,8 Mrd. € Boni ausgezahlt</div>
                <div class="text"><i>✓</i> Zentrales Ziel – "More quality for your life"</div>"""

# Replace the content-left section
f2 = re.sub(
    r'<div class="content-left">.*?</div>\s*</div>\s*<div class="content-right">',
    f'<div class="content-left">\n{new_text}\n            </div>\n            <div class="content-right">',
    f2,
    flags=re.DOTALL
)

# Write back
Path("/home/ubuntu/LR-Projekt/folie_02.html").write_text(f2)
print("✅ Folie 2 updated")

