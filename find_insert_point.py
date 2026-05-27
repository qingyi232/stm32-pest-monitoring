# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc_path = r"F:\26毕设单\基于stm32的农林病虫灾害监测系统\论文初稿 - 副本.docx"
doc = Document(doc_path)

# Find paragraphs related to hardware design figures
keywords = ['图4-2', '图5-1', '硬件总体框图', '硬件系统整体', '原理图', 
            '硬件结构设计', '引脚分配', '图4-', '图5-',
            '硬件系统实现', '4.2', '5.1']
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    for kw in keywords:
        if kw in txt and len(txt) > 3:
            print(f'[para {i}] {txt[:150]}')
            break
