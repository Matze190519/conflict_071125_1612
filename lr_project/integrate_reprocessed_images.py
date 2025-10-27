#!/usr/bin/env python3
"""Integrate all reprocessed images into presentation"""

import os
import shutil
import json

# Read the CSV results
csv_path = '/home/ubuntu/reprocess_all_images_no_frame.csv'
reprocessed_dir = '/home/ubuntu/REPROCESSED_FINAL'
target_dir = '/home/ubuntu/LR-Projekt/assets/images'

# Mapping from processed filenames to original filenames
mapping = {}

with open(csv_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()[1:]  # Skip header
    
    for line in lines:
        parts = line.strip().split(',')
        if len(parts) >= 4:
            original_path = parts[0].strip()
            status = parts[1].strip()
            processed_url = parts[2].strip()
            original_filename = parts[3].strip()
            
            if status == 'SUCCESS' and original_filename:
                # Extract processed filename from URL
                processed_filename = processed_url.split('/')[-1] if '/' in processed_url else None
                
                if processed_filename:
                    mapping[processed_filename] = original_filename

print(f"Found {len(mapping)} successful mappings")

# Copy all processed images to target directory
copied = 0
failed = 0

for processed_file in os.listdir(reprocessed_dir):
    if processed_file.endswith(('.png', '.PNG', '.jpg', '.jpeg', '.webp')):
        # Find original filename
        original_name = None
        
        # Try direct mapping first
        if processed_file in mapping:
            original_name = mapping[processed_file]
        else:
            # Try to find by checking if processed filename contains parts of original
            for proc_name, orig_name in mapping.items():
                if proc_name == processed_file:
                    original_name = orig_name
                    break
        
        if not original_name:
            # Try to extract from the encoded filename
            # Format: NUMBER_HASH_TIMESTAMP_na1fn_BASE64ENCODED.png
            parts = processed_file.split('_')
            if len(parts) >= 5:
                # The last part before extension might contain the original name
                import base64
                try:
                    encoded_part = '_'.join(parts[4:]).replace('.png', '').replace('.PNG', '').replace('.jpg', '').replace('.jpeg', '').replace('.webp', '')
                    decoded = base64.b64decode(encoded_part + '==').decode('utf-8', errors='ignore')
                    
                    # Extract filename from path
                    if '/' in decoded:
                        original_name = decoded.split('/')[-1]
                        # Remove _processed suffix if present
                        original_name = original_name.replace('_processed', '').replace('_final', '')
                except:
                    pass
        
        if original_name:
            source = os.path.join(reprocessed_dir, processed_file)
            target = os.path.join(target_dir, original_name)
            
            try:
                shutil.copy2(source, target)
                print(f"✓ {processed_file} → {original_name}")
                copied += 1
            except Exception as e:
                print(f"✗ {processed_file}: {e}")
                failed += 1
        else:
            print(f"? {processed_file}: Could not determine original filename")
            failed += 1

print(f"\n✅ Copied {copied} images")
print(f"❌ Failed {failed} images")

