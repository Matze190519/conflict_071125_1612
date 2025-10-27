#!/usr/bin/env python3
"""
Integrate all processed images into the presentation
"""

import csv
import shutil
import os
from pathlib import Path

# Read the CSV files to get the mapping
csv_files = [
    '/home/ubuntu/process_premium_blackgold_images.csv',
    '/home/ubuntu/process_remaining_20_images.csv'
]

target_dir = Path('/home/ubuntu/LR-Projekt/assets/images')
copied_count = 0
failed_count = 0

# Fixed images (manually resized)
fixed_images = {
    'coaching_schulung.png': '/home/ubuntu/coaching_schulung_FIXED.png',
    'freiheit_vs_fesseln_cropped.png': '/home/ubuntu/freiheit_vs_fesseln_cropped_FIXED.png',
    'karriereleiter_2024.png': '/home/ubuntu/karriereleiter_2024_FIXED.png'
}

print("=== INTEGRATING PROCESSED IMAGES ===\n")

# Copy fixed images first
print("Copying 3 fixed images...")
for filename, source_path in fixed_images.items():
    target_path = target_dir / filename
    if os.path.exists(source_path):
        shutil.copy2(source_path, target_path)
        print(f"✓ {filename}")
        copied_count += 1
    else:
        print(f"✗ {filename} - source not found")
        failed_count += 1

print(f"\nProcessing CSV files...")

for csv_file in csv_files:
    if not os.path.exists(csv_file):
        continue
        
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            subject = row.get('Subject', '')
            processed_image = row.get('Processed Image', '')
            status = row.get('Status', '')
            
            if not subject or not processed_image or status != 'success':
                continue
            
            # Extract original filename
            original_filename = os.path.basename(subject)
            
            # Skip if this is one of the fixed images
            if original_filename in fixed_images:
                continue
            
            # Get the processed image path
            if processed_image.startswith('http'):
                # It's a URL, skip (we have local files)
                continue
            
            source_path = Path(processed_image)
            target_path = target_dir / original_filename
            
            if source_path.exists():
                shutil.copy2(source_path, target_path)
                print(f"✓ {original_filename}")
                copied_count += 1
            else:
                print(f"✗ {original_filename} - source not found")
                failed_count += 1

print(f"\n=== SUMMARY ===")
print(f"✓ Successfully copied: {copied_count}")
print(f"✗ Failed: {failed_count}")
print(f"\nAll processed images have been integrated into:")
print(f"{target_dir}")

