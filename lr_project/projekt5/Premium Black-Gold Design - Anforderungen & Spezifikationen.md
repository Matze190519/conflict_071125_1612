# Premium Black-Gold Design - Anforderungen & Spezifikationen

## 🎯 KRITISCHE ANFORDERUNGEN (MUST HAVE)

### 1. **Exakte Bildgröße beibehalten**
Die verarbeiteten Bilder müssen **exakt die gleichen Dimensionen** wie die Originale haben, da sie nur in der Präsentation ausgetauscht werden.

**Beispiele:**
- Original: 1472x704 → Processed: 1472x704 ✅
- Original: 800x600 → Processed: 800x600 ✅
- **KEIN Padding, KEIN Cropping, KEIN Resizing!**

### 2. **Original-Farben beibehalten**
Alle Produkte, Texte und Logos müssen in ihren **Original-Farben** bleiben.

**Was bleibt original:**
- Weiße Flaschen bleiben weiß
- Grüne Pflanzen bleiben grün
- Rote Beeren bleiben rot
- Schwarze Texte bleiben schwarz
- Alle Logos in Original-Farben

**Nur Hintergrund wird schwarz + Gold-Effekte werden hinzugefügt!**

### 3. **Alle Inhalte vollständig erhalten**
Nichts darf verloren gehen oder abgeschnitten werden.

**Muss erhalten bleiben:**
- Alle Texte (z.B. "TOPSELLER! 77 MIO.")
- Alle Logos (z.B. Institut Fresenius)
- Alle Produkte
- Alle grafischen Elemente
- Komplettes Layout

### 4. **Bildgröße maximal nutzen**
Die Produkte/Inhalte sollen **90-95% der Canvas-Fläche** ausfüllen. Schwarzer Hintergrund nur minimal an den Rändern sichtbar (5-10%).

---

## 🎨 DESIGN-SPEZIFIKATIONEN

### **Hintergrund**

Der ursprüngliche helle/weiße Hintergrund wird durch **reines Schwarz** ersetzt.

**Farbe:** `#000000` (RGB: 0, 0, 0)

**Wichtig:** Nur der Hintergrund wird schwarz - alle Produkte und Inhalte behalten ihre Original-Farben!

---

### **Goldener Rahmen**

Ein dünner, eleganter Goldrahmen umrahmt das Bild.

**Position:** 97-98% der Bildgröße (sehr nah am Rand)

**Dicke:** 5-6 Pixel

**Farbe:** Heller Gold-Gradient
- Start: `#FFD700` (Bright Gold)
- Mitte: `#FFF4A3` (Very Bright Gold)
- Ende: `#FFD700` (Bright Gold)

**Form:** Leicht abgerundete Ecken (8px Border-Radius)

---

### **Massiver Glow-Effekt** ⭐ HAUPTEFFEKT!

Ein starker, weitreichender goldener Glow-Effekt strahlt vom Rahmen in den schwarzen Hintergrund.

**4 Schichten für maximale Intensität:**

**Schicht 1 (Innerster Glow):**
- Blur: 80px
- Farbe: Bright Gold `#FFD700`
- Opacity: 100%

**Schicht 2:**
- Blur: 150px
- Farbe: Bright Gold `#FFD700`
- Opacity: 90%

**Schicht 3:**
- Blur: 250px
- Farbe: Medium Gold `#E9D78E`
- Opacity: 70%

**Schicht 4 (Äußerster Glow):**
- Blur: 400px
- Farbe: Soft Gold `#C9A961`
- Opacity: 50%

**Wichtig:** Der Glow soll weit in den schwarzen Hintergrund strahlen und **NICHT** die Produktfarben verändern!

---

### **Funkelnde Sterne** ⭐

8 goldene Sterne mit Funkeln-Effekt verteilt im schwarzen Hintergrund.

**Form:** 4-zackiger Stern mit ausstrahlenden Lichtstrahlen (Twinkle/Sparkle-Effekt)

**Farbe:** Bright Gold `#FFD700`

**Größe:** Variierend (klein bis mittel)

**Position:** Verteilt in den schwarzen Randbereichen

**Effekt:** Jeder Stern hat 4 Lichtstrahlen die nach außen strahlen

---

### **Hexagone**

5 kleine goldene Sechsecke verteilt im schwarzen Hintergrund.

**Form:** Hexagon (Sechseck)

**Farbe:** Gold-Outline (transparenter Innenbereich)

**Größe:** Klein

**Position:** Verteilt in den schwarzen Randbereichen

---

### **Glaselemente**

4 semi-transparente Rechtecke an den Ecken.

**Form:** Rechteck mit abgerundeten Ecken

**Farbe:** Halbtransparentes Weiß mit weißem Rand

**Effekt:** Glassmorphism-Stil (leicht verschwommen)

**Position:** An den 4 Ecken des Bildes

---

### **Goldschimmer oben**

Ein subtiler goldener Schimmer am oberen Bildrand.

**Form:** Radialer Gradient (elliptisch)

**Farbe:** Halbtransparentes Gold

**Position:** Obere Mitte

**Wichtig:** Sehr subtil - kein harter Lichtstrahl, sondern weicher Schimmer!

---

### **Spiegelung unten**

Eine dezente Spiegelung der Produkte am unteren Bildrand.

**Opacity:** 30-40%

**Höhe:** Ca. 20% des Bildes

**Effekt:** Vertikal gespiegelt, nach unten ausblendend (Gradient Mask)

**Wichtig:** Nur bei Produktbildern (Flaschen, Autos) - NICHT bei Personen, Logos oder Landschaften!

---

## 📊 QUALITÄTSKONTROLLE - CHECKLISTE

Jedes verarbeitete Bild muss diese Kriterien erfüllen:

### **Technisch:**
- ✅ Exakt gleiche Dimensionen wie Original
- ✅ PNG-Format, hohe Qualität
- ✅ Keine Kompressionsartefakte

### **Farben:**
- ✅ Hintergrund ist reines Schwarz (#000000)
- ✅ Alle Produkte in Original-Farben
- ✅ Alle Texte in Original-Farben
- ✅ Alle Logos in Original-Farben

### **Inhalt:**
- ✅ Alle Texte vollständig lesbar
- ✅ Alle Logos vollständig sichtbar
- ✅ Alle Produkte vollständig sichtbar
- ✅ Nichts abgeschnitten oder gecroppt

### **Design:**
- ✅ Goldener Rahmen sichtbar und nah am Rand
- ✅ Massiver Glow weit ins Schwarz strahlend
- ✅ 8 funkelnde Sterne mit Strahlen
- ✅ 5 Hexagone sichtbar
- ✅ Glaselemente an Ecken
- ✅ Goldschimmer oben subtil
- ✅ Spiegelung unten (falls Produktbild)

### **Größe:**
- ✅ Bild füllt 90-95% der Fläche
- ✅ Schwarzer Rand nur 5-10% an den Rändern
- ✅ Produkte/Inhalte sind groß und prominent

---

## 🎯 REFERENZ-BEISPIEL

**Perfektes Beispiel:** `/home/ubuntu/test_variation_aloe_KEEP_COLORS.png`

Dieses Bild zeigt **exakt** wie das finale Design aussehen soll:
- Schwarzer Hintergrund ✅
- Produkte in Original-Farben ✅
- Massiver goldener Glow ✅
- Funkelnde Sterne ✅
- Alle Inhalte erhalten ✅
- Bild füllt den Raum ✅

**Alle 52 Bilder sollen GENAU SO aussehen - nur mit unterschiedlichem Inhalt!**

---

## ⚠️ HÄUFIGE FEHLER VERMEIDEN

### **NICHT machen:**
- ❌ Bildgröße ändern (Padding hinzufügen, croppen, resizen)
- ❌ Produkte gold färben (nur Hintergrund + Effekte sind gold!)
- ❌ Texte oder Logos verändern/entfernen
- ❌ Zu viel schwarzen Rand (Bild wird zu klein)
- ❌ Zu wenig Glow (muss massiv sein!)
- ❌ Sterne ohne Funkeln (müssen Strahlen haben!)

### **IMMER machen:**
- ✅ Exakte Original-Dimensionen beibehalten
- ✅ Alle Farben original lassen (außer Hintergrund)
- ✅ Massiven Glow hinzufügen
- ✅ Funkelnde Sterne mit Strahlen
- ✅ Bild maximal groß (90-95% der Fläche)

---

## 🚀 BATCH-PROCESSING

**52 Bilder** müssen verarbeitet werden (ohne Logos).

**Geschätzte Zeit:** 15-20 Minuten (ca. 1-2 Minuten pro Bild, max. 5 parallel)

**Output-Ordner:** `/home/ubuntu/LR-PROCESSED/`

**Dateinamen:** Original-Name + `_processed.png`

**Nach Verarbeitung:** Processed Images ersetzen Original-Bilder in `/home/ubuntu/LR-Projekt/assets/images/`

---

**READY TO GO! 🎯**

