# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Find all figure references and check if they have images
print("=== ALL FIGURE REFERENCES IN THESIS ===\n")

for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    
    # Check if paragraph contains an image
    has_image = False
    for run in p.runs:
        if 'graphicData' in run._element.xml:
            has_image = True
            break
    
    # Find figure captions
    if txt.startswith('图') and ('图' in txt[:3]) and len(txt) > 3 and len(txt) < 40:
        status = "HAS IMAGE" if has_image else "NO IMAGE"
        # Check if previous paragraph has image
        if i > 0:
            prev_p = doc.paragraphs[i-1]
            for run in prev_p.runs:
                if 'graphicData' in run._element.xml:
                    status = "IMAGE IN PREV PARA"
                    break
        print(f"  [{status:20s}] [para {i}] {txt}")

# Also check for paragraphs WITH images but no caption nearby
print("\n\n=== PARAGRAPHS WITH IMAGES ===")
for i, p in enumerate(doc.paragraphs):
    for run in p.runs:
        if 'graphicData' in run._element.xml:
            txt = p.text.strip()
            print(f"  [para {i}] text='{txt[:60]}' (image found)")
            break

# Check delivery materials for any existing images
print("\n\n=== DELIVERY MATERIALS IMAGES ===")
import os
base = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\405。于。农林病虫灾害监测系统 交货资料"
for root, dirs, files in os.walk(base):
    for f in files:
        if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            full = os.path.join(root, f)
            size = os.path.getsize(full)
            print(f"  {size:>10} bytes  {full}")
