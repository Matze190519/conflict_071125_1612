# LR LIFESTYLE-TEAM PRÄSENTATION - DESIGN-SYSTEM

**Stand:** 25. Oktober 2025  
**Version:** 1.0  
**Format:** 1280×720px (16:9)

---

## 🎨 FARB-PALETTE

### Gold-Gradient (Primär-Akzent)

Der Gold-Gradient ist das zentrale Design-Element und wird für Überschriften, Highlights und wichtige Zahlen verwendet.

```css
linear-gradient(135deg, 
  #9B7E3C 0%,    /* Dunkles Gold */
  #C9A961 15%,   /* Mittleres Gold */
  #E9D78E 30%,   /* Helles Gold */
  #F4E4A6 45%,   /* Sehr helles Gold (Peak) */
  #E9D78E 55%,   /* Helles Gold */
  #D5B455 70%,   /* Gold-Gelb */
  #C9A961 85%,   /* Mittleres Gold */
  #9B7E3C 100%   /* Dunkles Gold */
)
```

**Anwendung:**
- Überschriften (`.headline`)
- Highlights (`.highlight`)
- Icons (`.fact-icon`)
- Kreisbeschriftungen (`.circle-label`)
- Gold-Borders (`.gold-border`, `.gold-border-circle`)

### Basis-Farben

| Farbe | Hex-Code | Verwendung |
|-------|----------|------------|
| Schwarz | `#000000` | Hintergrund aller Folien |
| Weiß | `#FFFFFF` | Fließtext, Beschreibungen |
| Gold (Akzent) | `#E9D78E` | Partikel, Glow-Effekte |
| Gold (Standard) | `#D4AF37` | Icons (falls kein Gradient) |
| Dunkelgrau | `#1a1a1a` | Platzhalter (falls benötigt) |

---

## 📝 TYPOGRAFIE

### Schriftart

**Montserrat** (Google Fonts)  
Import: `https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700;900&display=swap`

### Schriftgrößen & Gewichte

| Element | Größe | Gewicht | Farbe | Line-Height |
|---------|-------|---------|-------|-------------|
| **Headline** | 36px | 900 | Gold-Gradient | 1.2 |
| **Text** | 20px | 400 | Weiß | 1.5 |
| **Highlight** | 20px | 700 | Gold-Gradient | inherit |
| **Icon** | 20px | - | Gold-Gradient | - |
| **Circle Label** | 13px | 700 | Gold-Gradient | 1.3 |
| **Titelfolie Text** | 36px | 900 | Gold-Gradient | 1.2 |

### Text-Styling

**Headline (Überschrift):**
```css
.headline {
    font-size: 36px;
    font-weight: 900;
    background: linear-gradient(135deg, #9B7E3C 0%, #C9A961 15%, #E9D78E 30%, #F4E4A6 45%, #E9D78E 55%, #D5B455 70%, #C9A961 85%, #9B7E3C 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.2;
    margin-bottom: 40px;
}
```

**Text (Fließtext):**
```css
.text {
    font-size: 20px;
    font-weight: 400;
    color: #FFFFFF;
    line-height: 1.5;
    margin-bottom: 20px;
}
```

**Highlight (Hervorhebung):**
```css
.highlight {
    background: linear-gradient(135deg, #9B7E3C 0%, #C9A961 15%, #E9D78E 30%, #F4E4A6 45%, #E9D78E 55%, #D5B455 70%, #C9A961 85%, #9B7E3C 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-weight: 700;
}
```

---

## 📐 LAYOUT-SYSTEM

### Foliengröße

**Feste Größe:** 1280px × 720px (16:9 Format)  
**Padding:** 80px 60px  
**Box-Sizing:** border-box

### Grid-System

**Standard 2-Spalten-Layout:**
```css
.slide-container {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 40px;
    align-items: center;
}
```

**Spalten:**
- `.content-left` - Text, Überschrift, Fakten
- `.content-right` - Bilder, Grafiken, Visualisierungen

### Z-Index-Hierarchie

| Element | Z-Index | Beschreibung |
|---------|---------|--------------|
| LR 40 Jahre Logo | 10 | Oben rechts, immer sichtbar |
| Content (Text/Bilder) | 5 | Haupt-Inhalte |
| Partikel | 2 | Animierte Gold-Partikel |
| Vignette | 1 | Dunkler Rand-Effekt |
| Wasserzeichen | 1 | Team Logo, transparent |

---

## 🖼️ BILD-STYLING

### Standard-Bild mit Gold-Border

**Rechteckige Bilder:**
```css
.image-wrapper {
    max-width: 100%;
    max-height: 400px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.gold-border {
    --gold-fill: #000;
    border: 3px solid transparent;
    border-radius: 8px;
    background: 
        linear-gradient(var(--gold-fill), var(--gold-fill)) padding-box,
        var(--gold-gradient) border-box;
    background-clip: padding-box, border-box;
    overflow: hidden;
}

.main-image {
    width: 100%;
    height: 100%;
    object-fit: contain;
    display: block;
    border-radius: inherit;
}
```

**Runde Bilder (Zertifikate, Badges):**
```css
.circle-wrapper {
    width: 200px;
    height: 200px;
    border-radius: 50%;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 0 20px rgba(233, 215, 142, 0.3);
}

.gold-border-circle {
    --gold-fill: #000;
    border: 3px solid transparent;
    border-radius: 50%;
    background: 
        linear-gradient(var(--gold-fill), var(--gold-fill)) padding-box,
        var(--gold-gradient) border-box;
    background-clip: padding-box, border-box;
    overflow: hidden;
}

/* Für weiße Hintergründe (z.B. Zertifikate) */
.white-fill {
    --gold-fill: #fff;
}

.circle-image {
    width: 100%;
    height: 100%;
    object-fit: contain;
}
```

### Border-Radius-Regeln

| Element-Typ | Border-Radius | Anwendung |
|-------------|---------------|-----------|
| Folien-Container | 8px | `.slide-container` |
| Bilder (Standard) | 8px | `.main-image`, `.image-wrapper` |
| Kreise | 50% | `.circle-wrapper`, `.gold-border-circle` |
| Logos | 0px | `.lr-logo`, `.watermark-logo` |

---

## 🎭 LOGO-PLATZIERUNG

### LR 40 Jahre Logo (Oben rechts)

```css
.lr-logo {
    position: absolute;
    top: 30px;
    right: 30px;
    height: 80px;
    width: auto;
    z-index: 10;
    filter: drop-shadow(0 0 15px rgba(233, 215, 142, 0.6));
    animation: logoGlow 4s ease-in-out infinite;
}
```

**Bild:** `assets/images/lr_40_jahre_logo_transparent.png`  
**Größe:** 80px Höhe (Breite automatisch)  
**Position:** 30px von oben, 30px von rechts  
**Effekt:** Glow-Animation

### Team Logo Wasserzeichen (Zentriert)

```css
.watermark-logo {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    height: 500px;
    width: auto;
    opacity: 0.08;
    z-index: 1;
    animation: watermarkPulse 6s ease-in-out infinite;
}
```

**Bild:** `assets/images/team_logo.png`  
**Größe:** 500px Höhe (Breite automatisch)  
**Position:** Zentriert (50% / 50%)  
**Opacity:** 0.08 (sehr transparent)  
**Effekt:** Pulse-Animation (0.08 ↔ 0.12)

---

## ✨ WOW-EFFEKTE & ANIMATIONEN

### 1. Pulsierender Gold-Rahmen

**Animation:** `borderPulse` (4s, infinite)  
**Effekt:** Box-Shadow wechselt zwischen schwach und stark

```css
@keyframes borderPulse {
    0%, 100% { 
        box-shadow: 
            0 0 40px rgba(233, 215, 142, 0.4),
            0 0 80px rgba(233, 215, 142, 0.2),
            inset 0 0 30px rgba(233, 215, 142, 0.15);
    }
    50% { 
        box-shadow: 
            0 0 60px rgba(233, 215, 142, 0.6),
            0 0 120px rgba(233, 215, 142, 0.3),
            inset 0 0 40px rgba(233, 215, 142, 0.2);
    }
}
```

### 2. Leuchtende Überschriften

**Animation:** `headlineGlow` (3s, infinite)  
**Effekt:** Text-Shadow + Brightness + 3D-Transform

```css
@keyframes headlineGlow {
    0%, 100% { 
        filter: brightness(1) drop-shadow(0 0 10px rgba(233, 215, 142, 0.5));
        transform: translateZ(0);
    }
    50% { 
        filter: brightness(1.2) drop-shadow(0 0 20px rgba(233, 215, 142, 0.8));
        transform: translateZ(5px);
    }
}
```

### 3. Shimmer-Effekt

**Animation:** `shimmer` (3s, infinite)  
**Effekt:** Brightness + Drop-Shadow für Highlights

```css
@keyframes shimmer {
    0%, 100% { 
        filter: brightness(1) drop-shadow(0 0 8px rgba(233, 215, 142, 0.6));
    }
    50% { 
        filter: brightness(1.3) drop-shadow(0 0 15px rgba(233, 215, 142, 0.9));
    }
}
```

### 4. Goldene Partikel

**Anzahl:** 15 Partikel pro Folie  
**Animation:** `particleFloat` (7-10s, infinite)  
**Effekt:** Aufsteigend von unten nach oben mit Opacity-Fade

```css
.particle {
    position: absolute;
    width: 3px;
    height: 3px;
    background: radial-gradient(circle, rgba(233, 215, 142, 1) 0%, rgba(233, 215, 142, 0) 70%);
    border-radius: 50%;
    animation: particleFloat 8s ease-in-out infinite;
    opacity: 0;
    box-shadow: 0 0 10px rgba(233, 215, 142, 0.8);
}

@keyframes particleFloat {
    0% {
        transform: translateY(100vh) translateX(0) scale(0);
        opacity: 0;
    }
    10% { opacity: 1; }
    90% { opacity: 1; }
    100% {
        transform: translateY(-100px) translateX(100px) scale(1.5);
        opacity: 0;
    }
}
```

**Staggering:** Jeder Partikel hat individuelle `left`, `animation-delay` und `animation-duration` Werte

### 5. Entrance-Animationen

**fadeInUp** (Überschriften):
```css
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
```

**fadeInLeft** (Text-Bereiche):
```css
@keyframes fadeInLeft {
    from {
        opacity: 0;
        transform: translateX(-30px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}
```

**fadeInRight** (Bilder):
```css
@keyframes fadeInRight {
    from {
        opacity: 0;
        transform: translateX(30px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}
```

### 6. 3D-Bilder mit Hover-Effekt

```css
.main-image, .car-frame {
    box-shadow: 
        0 10px 40px rgba(0, 0, 0, 0.7),
        0 0 30px rgba(233, 215, 142, 0.3),
        inset 0 0 20px rgba(233, 215, 142, 0.1);
    transition: all 0.4s ease;
}

.main-image:hover, .car-frame:hover {
    transform: scale(1.02) translateY(-5px);
    box-shadow: 
        0 15px 50px rgba(0, 0, 0, 0.8),
        0 0 50px rgba(233, 215, 142, 0.5),
        inset 0 0 30px rgba(233, 215, 142, 0.15);
}
```

### 7. Vignette-Effekt

```css
.slide-container::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: radial-gradient(ellipse at center, transparent 0%, rgba(0,0,0,0.3) 100%);
    pointer-events: none;
    z-index: 1;
}
```

---

## 🔧 KOMPONENTEN

### Fact-Item (Aufzählungspunkt mit Icon)

```css
.fact-item {
    display: flex;
    align-items: flex-start;
    margin-bottom: 25px;
}

.fact-icon {
    background: linear-gradient(135deg, #9B7E3C 0%, #E9D78E 50%, #9B7E3C 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-size: 20px;
    margin-right: 15px;
    margin-top: 2px;
    flex-shrink: 0;
}

.fact-text {
    font-size: 20px;
    font-weight: 400;
    color: #FFFFFF;
    line-height: 1.5;
    margin: 0;
}
```

**HTML-Struktur:**
```html
<div class="fact-item">
    <i class="fas fa-heartbeat fact-icon"></i>
    <p class="fact-text"><span class="highlight">77 Millionen Liter</span> Aloe Vera produziert</p>
</div>
```

### Circle-Item (Runde Badges/Zertifikate)

```css
.circles-container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    width: 100%;
    max-width: 680px;
    margin: 0 auto;
}

.circle-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
}

.circle-wrapper {
    width: 200px;
    height: 200px;
    border-radius: 50%;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 0 20px rgba(233, 215, 142, 0.3);
}

.circle-label {
    font-size: 13px;
    font-weight: bold;
    text-align: center;
    background: linear-gradient(135deg, #9B7E3C 0%, #E9D78E 50%, #9B7E3C 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.3;
    min-height: 30px;
}
```

**HTML-Struktur:**
```html
<div class="circle-item">
    <div class="circle-wrapper gold-border-circle white-fill">
        <img src="assets/images/dermatest.svg" alt="Dermatest" class="circle-image">
    </div>
    <div class="circle-label">DERMATEST<br>ZERTIFIZIERT</div>
</div>
```

---

## 📦 EXTERNE RESSOURCEN

### Google Fonts
```html
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700;900&display=swap" rel="stylesheet">
```

### Font Awesome Icons
```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
```

### WOW-Effects CSS
```html
<link rel="stylesheet" href="assets/css/wow-effects.css">
```

---

## 🎯 DESIGN-REGELN (NICHT VERHANDELBAR!)

1. **Gold-Farbe:** Muss als "Gold" wahrgenommen werden, NICHT als Gelb
2. **Border-Radius:** Alle Bilder 8px, Logos 0px, Kreise 50%
3. **Bilder-Border:** Deutlich sichtbarer Gold-Gradient Border (3px)
4. **Logos:** LR 40 Jahre Logo oben rechts (80px), Team Logo zentriert (500px, Opacity 0.08)
5. **Schriftart:** Montserrat (Google Fonts)
6. **Foliengröße:** 1280×720px (16:9) - NICHT ändern!
7. **WOW-Effekte:** Alle Animationen aus wow-effects.css verwenden
8. **Partikel:** Genau 15 Partikel pro Folie
9. **Grid:** 2 Spalten (Text links, Bild rechts) - außer Titelfolie
10. **Farben:** Schwarz-Gold-Design, weißer Text für Fließtext

---

## 📱 ACCESSIBILITY

### Reduced Motion

Für Nutzer mit `prefers-reduced-motion`:
```css
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}
```

---

**Erstellt am:** 25. Oktober 2025  
**Version:** 1.0  
**Status:** ✅ Vollständig dokumentiert

