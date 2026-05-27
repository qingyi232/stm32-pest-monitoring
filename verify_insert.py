# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

print("=== Paragraphs around insertion point ===")
for i in range(350, 375):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        txt = p.text.strip()
        has_img = any(run._element.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing') or 
                      run._element.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}object')
                      for run in p.runs)
        # Check for inline images
        img_check = False
        for run in p.runs:
            if run._element.xml and 'graphicData' in run._element.xml:
                img_check = True
                break
        status = " [HAS IMAGE]" if img_check else ""
        if txt or img_check:
            print(f'[para {i}]{status} {txt[:120]}')

print(f'\nTotal paragraphs in document: {len(doc.paragraphs)}')
