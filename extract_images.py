# -*- coding: utf-8 -*-
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
out_dir = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\extracted_images"
os.makedirs(out_dir, exist_ok=True)

doc = Document(doc_path)

# Extract all images from the docx
image_count = 0
for rel in doc.part.rels.values():
    if "image" in rel.reltype:
        image_count += 1
        img = rel.target_part
        ext = os.path.splitext(img.partname)[1]
        filename = f"image_{image_count}{ext}"
        filepath = os.path.join(out_dir, filename)
        with open(filepath, 'wb') as f:
            f.write(img.blob)
        size = len(img.blob)
        print(f"  Extracted: {filename} ({size} bytes)")

print(f"\nTotal images extracted: {image_count}")
print(f"Saved to: {out_dir}")

# Map images to figure captions
print("\n=== IMAGE-FIGURE MAPPING ===")
img_idx = 0
for i, p in enumerate(doc.paragraphs):
    for run in p.runs:
        if 'graphicData' in run._element.xml:
            img_idx += 1
            # Find nearest caption
            caption = ""
            for j in range(max(0, i-2), min(len(doc.paragraphs), i+3)):
                txt = doc.paragraphs[j].text.strip()
                if txt.startswith('图') and '-' in txt and len(txt) < 50:
                    caption = txt
                    break
            print(f"  image_{img_idx} -> {caption if caption else 'no caption found'} (para {i})")
            break
