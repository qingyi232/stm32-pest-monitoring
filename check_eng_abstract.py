# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

print("=== ENGLISH ABSTRACT PARAGRAPHS (79-90) ===")
for i in range(79, 92):
    if i < len(doc.paragraphs):
        txt = doc.paragraphs[i].text.strip()
        print(f'\n[para {i}] (runs={len(doc.paragraphs[i].runs)}) full text:')
        print(repr(txt))
