# Premium Black-Gold Design - Briefing für KI-Bildbearbeitung

## 🎯 ZIEL

Verarbeite **56 Produktbilder** mit einem **einheitlichen Premium Black-Gold Design**. Jedes Bild soll **exakt das gleiche Design** bekommen - nur der Bildinhalt ist unterschiedlich.

---

## 📐 TECHNISCHE ANFORDERUNGEN

### **1. BILDGRÖSSE & DIMENSIONEN**

**KRITISCH:** Jedes Bild MUSS seine **Original-Dimensionen** behalten!

- **KEINE Größenänderung**
- **KEIN Padding hinzufügen**
- **KEIN Cropping**
- **KEINE Verzerrung**

**Beispiele:**
- Wenn Original = 1184x864 → Output = 1184x864
- Wenn Original = 1024x1024 → Output = 1024x1024
- Wenn Original = 800x600 → Output = 800x600

**Alle Effekte müssen proportional zur Bildgröße skaliert werden!**

---

## 🎨 DESIGN-SPEZIFIKATIONEN

### **2. HINTERGRUND**

**Farbe:** Reines Schwarz `#000000` (RGB: 0, 0, 0)

**NICHT:**
- Grau
- Beige
- Dunkelgrau
- Transparent

**NUR:** Absolutes Schwarz!

---

### **3. GOLDENER RAHMEN**

**Position:** 92-95% der Bildgröße (5-8% Abstand vom Rand)

**Beispiel bei 1184px Breite:**
- Rahmen-Breite: ca. 1090-1125px
- Abstand links/rechts: ca. 30-47px

**Dicke:** 5-8px (proportional zur Bildgröße)

**Farbe:** Gold-Gradient
```
linear-gradient(135deg, 
  #9B7E3C 0%,    /* Dunkles Gold */
  #E9D78E 50%,   /* Helles Gold */
  #9B7E3C 100%   /* Dunkles Gold */
)
```

**Form:** Rechteckig mit **8px Border-Radius** (leicht abgerundete Ecken)

**NICHT:** Rund, oval, oder stark abgerundet!

---

### **4. MASSIVER GLOW-EFFEKT** ⭐ WICHTIGSTER EFFEKT!

**Der Glow muss MASSIV und DEUTLICH SICHTBAR sein!**

**3 Schichten:**

**Schicht 1 (Innerster Glow):**
- Blur: 100px
- Spread: 20px
- Farbe: `rgba(233, 215, 142, 1.0)` (Helles Gold, 100% Opacity)
- Effekt: Intensiver goldener Schein direkt am Rahmen

**Schicht 2 (Mittlerer Glow):**
- Blur: 200px
- Spread: 40px
- Farbe: `rgba(201, 169, 97, 0.8)` (Mittleres Gold, 80% Opacity)
- Effekt: Weicherer Übergang ins Schwarz

**Schicht 3 (Äußerer Glow):**
- Blur: 300px
- Spread: 60px
- Farbe: `rgba(155, 126, 60, 0.5)` (Dunkles Gold, 50% Opacity)
- Effekt: Sanfter Ausklang weit ins Schwarz hinein

**Wichtig:** Der Glow soll **weit ins schwarze Hintergrund** gehen - nicht nur am Rahmen kleben!

---

### **5. GLASSELEMENTE** (4 Stück)

**Form:** Rechtecke mit abgerundeten Ecken

**Größe:** Proportional zur Bildgröße
- Bei 1184x864: ca. 120x80px
- Bei kleineren Bildern: entsprechend kleiner

**Farbe:** Halbtransparentes Weiß
```
background: rgba(255, 255, 255, 0.08)
border: 2px solid rgba(255, 255, 255, 0.15)
backdrop-filter: blur(10px)
```

**Positionen (in Prozent der Bildgröße):**

1. **Glas 1 (Links oben):**
   - X: 8% von links
   - Y: 12% von oben
   - Rotation: -15°

2. **Glas 2 (Rechts oben):**
   - X: 75% von links
   - Y: 8% von oben
   - Rotation: 20°

3. **Glas 3 (Links unten):**
   - X: 12% von links
   - Y: 70% von oben
   - Rotation: 10°

4. **Glas 4 (Rechts unten):**
   - X: 80% von links
   - Y: 75% von oben
   - Rotation: -12°

**Border-Radius:** 8px

---

### **6. HEXAGONE** (5 Stück)

**Form:** Sechseck (Hexagon)

**Größe:** Proportional zur Bildgröße
- Bei 1184x864: ca. 40x40px
- Bei kleineren Bildern: entsprechend kleiner

**Farbe:** Halbtransparentes Gold
```
border: 2px solid rgba(233, 215, 142, 0.25)
background: rgba(155, 126, 60, 0.1)
```

**Positionen (in Prozent der Bildgröße):**

1. **Hex 1 (Links oben):**
   - X: 15% von links
   - Y: 18% von oben

2. **Hex 2 (Rechts oben):**
   - X: 82% von links
   - Y: 15% von oben

3. **Hex 3 (Mitte):**
   - X: 50% von links
   - Y: 50% von oben

4. **Hex 4 (Links unten):**
   - X: 18% von links
   - Y: 78% von oben

5. **Hex 5 (Rechts unten):**
   - X: 85% von links
   - Y: 82% von oben

**Rotation:** Zufällig zwischen 0° und 30°

---

### **7. GOLDENE STERNE** (6 Stück)

**Form:** 4-zackiger Stern (Diamant-Form)

**Größe:** Proportional zur Bildgröße
- Bei 1184x864: ca. 15x15px
- Bei kleineren Bildern: entsprechend kleiner

**Farbe:** Helles Gold mit Glow
```
background: rgba(233, 215, 142, 0.9)
box-shadow: 0 0 20px rgba(233, 215, 142, 0.8)
```

**Positionen (in Prozent der Bildgröße):**

1. **Stern 1:** X: 10%, Y: 25%
2. **Stern 2:** X: 88%, Y: 22%
3. **Stern 3:** X: 25%, Y: 45%
4. **Stern 4:** X: 75%, Y: 55%
5. **Stern 5:** X: 20%, Y: 85%
6. **Stern 6:** X: 90%, Y: 88%

**Rotation:** 45° (Diamant-Form)

**Glow:** Jeder Stern hat einen kleinen goldenen Glow (20px Blur)

---

### **8. GOLDSCHIMMER OBEN** (Optional)

**Position:** Obere Mitte des Bildes

**Größe:** 30-40% der Bildbreite

**Form:** Weicher, diffuser Schimmer (KEINE Lichtstrahlen!)

**Farbe:** Halbtransparentes Gold
```
radial-gradient(ellipse, 
  rgba(233, 215, 142, 0.15) 0%, 
  transparent 70%
)
```

**Wichtig:** Sehr subtil - nur ein sanfter Schimmer, KEINE harten Kanten!

---

### **9. SPIEGELUNG** (Nur bei bestimmten Bildern)

**Wann:** Nur bei Produkten, Flaschen, Autos (nicht bei Personen, Landschaften, Logos!)

**Wie:**
- Untere 20% des Bildes
- Vertikale Spiegelung
- Opacity: 30-40%
- Weicher Übergang nach unten (Gradient Mask)

**Beispiele wo Spiegelung OK ist:**
- ZeitGard Produkte
- Aloe Vera Flaschen
- Iconic Elixirs
- Autos

**Beispiele wo KEINE Spiegelung:**
- Logos
- Personen
- Landschaften
- Gebäude

---

## 🎯 KONSISTENZ-REGELN

### **KRITISCH: ALLE 56 BILDER MÜSSEN IDENTISCH AUSSEHEN!**

**Das bedeutet:**

1. **Gleiche Rahmen-Position** (relativ zur Bildgröße)
2. **Gleiche Glow-Intensität** (proportional skaliert)
3. **Gleiche Element-Positionen** (in Prozent)
4. **Gleiche Farben** (exakt die gleichen Hex/RGB-Werte)
5. **Gleiche Effekt-Stärken** (proportional zur Bildgröße)

**Unterschiedlich ist NUR:**
- Der Bildinhalt (Produkt, Person, Landschaft, etc.)
- Die Bildgröße (aber alle Effekte skalieren proportional!)

---

## 📊 QUALITÄTSKONTROLLE

### **Checkliste für jedes Bild:**

✅ Hintergrund ist **reines Schwarz** (#000000)?
✅ Rahmen ist **goldener Gradient** mit korrektem Abstand?
✅ Glow ist **massiv sichtbar** und geht weit ins Schwarz?
✅ **4 Glaselemente** an den richtigen Positionen?
✅ **5 Hexagone** an den richtigen Positionen?
✅ **6 Sterne** mit Glow an den richtigen Positionen?
✅ Goldschimmer oben ist **subtil** (nicht zu stark)?
✅ Spiegelung nur bei **Produkten** (nicht bei Personen/Logos)?
✅ **Original-Dimensionen** beibehalten?
✅ Alle Effekte **proportional skaliert**?

---

## 📁 OUTPUT-ANFORDERUNGEN

### **Dateiformat:**
- **Format:** PNG (für Transparenz-Unterstützung)
- **Qualität:** Maximal (keine Kompression)
- **Farbraum:** sRGB

### **Dateinamen:**
- Original-Dateiname + `_processed`
- Beispiel: `zeitgard.png` → `zeitgard_processed.png`

### **Ordnerstruktur:**
```
/processed_images/
  ├── aloe_vera_topseller_processed.png
  ├── zeitgard_processed.png
  ├── iconic_elixirs_processed.png
  └── ... (alle 56 Bilder)
```

---

## 🎨 REFERENZBILD

**Verwende dieses Bild als Referenz:**
- `zeitgard_GROSS.png` (1184x864)

**Dieses Bild zeigt das perfekte Design!**

Alle anderen Bilder sollen **exakt so** aussehen - nur mit unterschiedlichem Inhalt!

---

## ⚠️ HÄUFIGE FEHLER VERMEIDEN

### **NICHT machen:**

❌ Hintergrund grau/beige statt schwarz
❌ Glow zu schwach (muss MASSIV sein!)
❌ Rahmen direkt am Bildrand (braucht Abstand!)
❌ Glaselemente zu transparent (müssen sichtbar sein!)
❌ Bildgröße ändern (MUSS Original bleiben!)
❌ Padding hinzufügen (verändert Dimensionen!)
❌ Unterschiedliche Designs für verschiedene Bilder
❌ Lichtstrahlen statt weichem Schimmer
❌ Spiegelung bei Personen/Logos

### **IMMER machen:**

✅ Reines Schwarz (#000000)
✅ Massiver, weitreichender Glow
✅ Rahmen mit 5-8% Abstand vom Rand
✅ Alle Effekte proportional skalieren
✅ Original-Dimensionen beibehalten
✅ Konsistentes Design über alle Bilder
✅ Weicher Goldschimmer (subtil!)
✅ Spiegelung nur bei Produkten

---

## 🚀 BATCH-PROCESSING

**Wichtig für 56 Bilder:**

1. **Template erstellen:** Erst ein Bild perfekt machen
2. **Freigabe einholen:** Zeigen und bestätigen lassen
3. **Batch-Verarbeitung:** Dann alle 56 Bilder mit EXAKT dem gleichen Template
4. **Qualitätskontrolle:** Stichproben prüfen (z.B. Bild 1, 28, 56)

---

## 📞 FRAGEN?

Bei Unklarheiten:
- Referenzbild `zeitgard_GROSS.png` anschauen
- Im Zweifelsfall: **Konsistenz** wichtiger als Perfektion
- Lieber **zu viel Glow** als zu wenig!
- Lieber **zu dunkel** (schwarz) als zu hell (grau)!

---

**VIEL ERFOLG!** 🎨✨

