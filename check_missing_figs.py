# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Find figure captions and check neighboring paragraphs for images
print("=== FIGURE STATUS REPORT ===\n")

def has_image(para):
    for run in para.runs:
        if 'graphicData' in run._element.xml:
            return True
    return False

for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if txt.startswith('图') and len(txt) > 3 and len(txt) < 50 and '-' in txt:
        # Check prev, current, and next paragraphs for images
        prev_img = has_image(doc.paragraphs[i-1]) if i > 0 else False
        curr_img = has_image(p)
        next_img = has_image(doc.paragraphs[i+1]) if i+1 < len(doc.paragraphs) else False
        
        if prev_img or curr_img or next_img:
            loc = "prev" if prev_img else ("curr" if curr_img else "next")
            print(f"  ✓ [para {i}] {txt} (image in {loc} para)")
        else:
            print(f"  ✗ [para {i}] {txt} === MISSING IMAGE ===")
