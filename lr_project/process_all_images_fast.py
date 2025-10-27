#!/usr/bin/env python3
from PIL import Image
import os
from pathlib import Path

SOURCE = Path("/home/ubuntu/BILDER_FINAL_CLEAN_ELEGANT")
DEST = Path("/home/ubuntu/LR-Projekt/assets/images")

print("🚀 Processing all 53 images...")

for img_file in SOURCE.glob("*.png"):
    img = Image.open(img_file).convert("RGBA")
    w, h = img.size
    cropped = img.crop((60, 60, w-60, h-60))
    output = DEST / img_file.name
    cropped.save(output, "PNG", optimize=True)
    print(f"✅ {img_file.name}")

print("\n🎉 ALL IMAGES PROCESSED!")

